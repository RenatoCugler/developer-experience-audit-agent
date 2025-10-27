#!/usr/bin/env python3
"""
Enhanced OpenAI agent with Developer Experience Audit capabilities.
Integrates with GitHub MCP tools to perform repository audits.
"""

import os
import re
from typing import List, Dict, Optional, Tuple
from datetime import datetime
from openai import OpenAI
from dotenv import load_dotenv
from audit_agent import DeveloperExperienceAuditAgent

# Load environment variables
load_dotenv()

class BasicAgent:
    """A simple agent that uses OpenAI's GPT model to respond to user queries."""
    
    def __init__(self, model: str = "gpt-3.5-turbo"):
        """
        Initialize the agent with OpenAI client and audit capabilities.
        
        Args:
            model (str): The OpenAI model to use (default: gpt-3.5-turbo)
        """
        self.api_key = os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError("OPENAI_API_KEY environment variable is required")
        
        self.client = OpenAI(api_key=self.api_key)
        self.model = model
        self.conversation_history: List[Dict[str, str]] = []
        
        # Initialize audit agent for repository evaluations
        self.audit_agent = DeveloperExperienceAuditAgent(model="gpt-4")
        
    def add_system_message(self, message: str):
        """Add a system message to set the agent's behavior."""
        self.conversation_history.insert(0, {
            "role": "system",
            "content": message
        })
    
    def chat(self, user_message: str) -> str:
        """
        Send a message to the agent and get a response.
        Handles both regular chat and repository audit requests.
        
        Args:
            user_message (str): The user's message
            
        Returns:
            str: The agent's response
        """
        # Check if this is a repository audit request
        if self.is_audit_request(user_message):
            github_url = self.extract_github_url(user_message)
            if github_url:
                return self.perform_repository_audit(github_url)
            else:
                return "❌ Could not extract GitHub URL from your message. Please provide a valid GitHub repository URL."
        
        # Add user message to conversation history
        self.conversation_history.append({
            "role": "user",
            "content": user_message
        })
        
        try:
            # Make API call to OpenAI
            response = self.client.chat.completions.create(
                model=self.model,
                messages=self.conversation_history,
                temperature=0.7,
                max_tokens=1000
            )
            
            # Extract the assistant's response
            assistant_message = response.choices[0].message.content
            
            # Add assistant response to conversation history
            self.conversation_history.append({
                "role": "assistant",
                "content": assistant_message
            })
            
            return assistant_message
            
        except Exception as e:
            error_message = f"Error communicating with OpenAI: {str(e)}"
            print(error_message)
            return error_message
    
    def clear_history(self):
        """Clear the conversation history (except system messages)."""
        system_messages = [msg for msg in self.conversation_history if msg["role"] == "system"]
        self.conversation_history = system_messages
    
    def get_conversation_history(self) -> List[Dict[str, str]]:
        """Get the current conversation history."""
        return self.conversation_history.copy()
    
    def set_model(self, model: str):
        """Change the OpenAI model being used."""
        self.model = model
    
    def parse_github_url(self, url: str) -> Tuple[str, str]:
        """
        Parse GitHub URL to extract owner and repo name.
        
        Args:
            url (str): GitHub repository URL
            
        Returns:
            Tuple[str, str]: (owner, repo)
        """
        return self.audit_agent.parse_github_url(url)
    
    def is_audit_request(self, message: str) -> bool:
        """
        Check if the user message is requesting a repository audit.
        
        Args:
            message (str): User message
            
        Returns:
            bool: True if this is an audit request
        """
        audit_keywords = ['audit', 'evaluate', 'analyze', 'review', 'assess', 'check']
        github_patterns = [
            r'github\.com[/:]([\w\-\.]+)/([\w\-\.]+)',
            r'https?://github\.com[/:]([\w\-\.]+)/([\w\-\.]+)',
            r'^([\w\-\.]+)/([\w\-\.]+)$'
        ]
        
        message_lower = message.lower()
        
        # Check for audit keywords + GitHub URL pattern
        has_audit_keyword = any(keyword in message_lower for keyword in audit_keywords)
        has_github_url = any(re.search(pattern, message) for pattern in github_patterns)
        
        return has_audit_keyword and has_github_url
    
    def extract_github_url(self, message: str) -> Optional[str]:
        """
        Extract GitHub URL from user message.
        
        Args:
            message (str): User message
            
        Returns:
            Optional[str]: GitHub URL if found
        """
        github_patterns = [
            r'(https?://github\.com[/:]([\w\-\.]+)/([\w\-\.]+)(?:\.git)?/?)',
            r'github\.com[/:]([\w\-\.]+)/([\w\-\.]+)(?:\.git)?/?',
            r'\b([\w\-\.]+)/([\w\-\.]+)\b'  # Simple owner/repo format
        ]
        
        for i, pattern in enumerate(github_patterns):
            match = re.search(pattern, message)
            if match:
                if i == 0:  # Full URL with protocol
                    return match.group(1).rstrip('/')
                elif i == 1:  # github.com without protocol  
                    return f"https://{match.group().rstrip('/')}"
                else:  # owner/repo format
                    return f"https://github.com/{match.group().rstrip('/')}"
        
        return None
    
    def perform_repository_audit(self, repo_url: str) -> str:
        """
        Perform a complete repository audit using GitHub MCP tools.
        This method coordinates the audit process.
        
        Args:
            repo_url (str): GitHub repository URL
            
        Returns:
            str: Audit report or instructions for MCP usage
        """
        try:
            owner, repo = self.parse_github_url(repo_url)
            
            # Return instructions for MCP integration
            return f"""
🔍 **Repository Audit Request Detected**

Repository: `{owner}/{repo}`
URL: {repo_url}

**Next Steps:**
To perform the complete audit, I need to use GitHub MCP tools to:

1. **Fetch README.md content** from the repository
2. **Analyze the content** using the Developer Experience criteria
3. **Generate a comprehensive audit report**

**Please provide the README.md content** from the repository, or ensure GitHub MCP tools are available to fetch it automatically.

**Audit Criteria (from instructions.md):**
- Project Identity & Purpose (10%)
- Installation & Setup (25%) 
- Quick Start Guide (20%)
- Architecture & Technical Overview (15%)
- Development Workflow (15%)
- API/Usage Documentation (10%)
- Contributing & Maintenance (5%)

**Scoring:**
- 0-5 scale for each category
- Weighted average for final score
- <3.0 = CONDITIONAL FAIL
- Missing README (<50 chars) = CRITICAL FAILURE

Would you like me to proceed with the audit once the repository content is available?
            """.strip()
            
        except ValueError as e:
            return f"❌ Error parsing GitHub URL: {e}"
        except Exception as e:
            return f"❌ Unexpected error during audit setup: {e}"

def main():
    """Main function to demonstrate the agent."""
    try:
        # Create the agent
        agent = BasicAgent()
        
        # Set up the agent's personality/behavior
        agent.add_system_message(
            "You are a helpful AI assistant. Be concise, friendly, and informative in your responses."
        )
        
        print("🤖 Enhanced OpenAI Agent with Developer Experience Audit!")
        print("Regular chat + Repository audit capabilities")
        print()
        print("💬 Chat Commands:")
        print("- Type any message for regular conversation")
        print("- 'quit' or 'exit' to stop")
        print("- 'clear' to clear conversation history")
        print()
        print("🔍 Audit Commands:")
        print("- audit <github-url> : Evaluate repository developer experience")
        print("- analyze <github-url> : Same as audit")
        print("- review https://github.com/owner/repo : Evaluate specific repository")
        print("-" * 70)
        
        while True:
            # Get user input
            user_input = input("\n👤 You: ").strip()
            
            # Check for exit commands
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("\n🤖 Goodbye! Thanks for chatting!")
                break
            
            # Check for clear command
            if user_input.lower() == 'clear':
                agent.clear_history()
                agent.add_system_message(
                    "You are a helpful AI assistant. Be concise, friendly, and informative in your responses."
                )
                print("\n🤖 Conversation history cleared!")
                continue
            
            # Skip empty input
            if not user_input:
                continue
            
            # Get agent response
            print("\n🤖 Agent: ", end="")
            response = agent.chat(user_input)
            print(response)
            
    except KeyboardInterrupt:
        print("\n\n🤖 Conversation interrupted. Goodbye!")
    except Exception as e:
        print(f"\n❌ Error: {e}")

if __name__ == "__main__":
    main()