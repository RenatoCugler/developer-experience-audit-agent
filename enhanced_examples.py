#!/usr/bin/env python3
"""
Enhanced example usage showing audit capabilities.
"""

from agent import BasicAgent

def example_audit_request():
    """Example of audit functionality."""
    print("=== Example: Repository Audit ===")
    
    agent = BasicAgent()
    agent.add_system_message(
        "You are a Developer Experience Audit Agent. You can analyze GitHub repositories and provide detailed feedback."
    )
    
    # Test audit request detection
    test_messages = [
        "audit https://github.com/microsoft/vscode",
        "Can you analyze the repository github.com/facebook/react?",
        "Please review microsoft/TypeScript for developer experience",
        "evaluate https://github.com/python/cpython"
    ]
    
    for msg in test_messages:
        print(f"\n👤 User: {msg}")
        response = agent.chat(msg)
        print(f"🔍 Agent: {response[:200]}...")

def example_mixed_conversation():
    """Example mixing regular chat with audit requests."""
    print("\n=== Example: Mixed Conversation ===")
    
    agent = BasicAgent()
    agent.add_system_message("You are a helpful development assistant with audit capabilities.")
    
    # Regular conversation
    response1 = agent.chat("Hello! What can you help me with?")
    print(f"🤖 Agent: {response1}")
    
    # Audit request
    response2 = agent.chat("audit https://github.com/octocat/Hello-World")
    print(f"\n🔍 Audit Response: {response2[:300]}...")
    
    # Back to regular chat
    response3 = agent.chat("What makes a good README file?")
    print(f"\n🤖 Agent: {response3[:200]}...")

def example_url_parsing():
    """Example of URL parsing capabilities."""
    print("\n=== Example: URL Parsing ===")
    
    agent = BasicAgent()
    
    test_urls = [
        "https://github.com/microsoft/vscode",
        "github.com/facebook/react",
        "microsoft/TypeScript",
        "https://github.com/python/cpython.git",
        "invalid-url-format"
    ]
    
    for url in test_urls:
        try:
            owner, repo = agent.parse_github_url(url)
            print(f"✅ {url} → {owner}/{repo}")
        except ValueError as e:
            print(f"❌ {url} → {e}")

def example_audit_integration():
    """Example showing how audit integrates with MCP tools."""
    print("\n=== Example: MCP Integration Guide ===")
    
    print("""
    🔧 For full audit functionality, the agent expects:
    
    1. GitHub MCP Tools Available:
       - mcp_github_github_get_file_contents
       - mcp_github_github_search_repositories
    
    2. Workflow:
       User: "audit https://github.com/owner/repo"
       → Agent extracts owner/repo
       → Calls MCP tool to fetch README.md
       → Evaluates content using OpenAI
       → Generates structured report
    
    3. Report Format:
       - Executive Summary with score/status
       - Category breakdown with weights
       - Detailed findings (strengths/gaps/improvements)
       - Governance recommendations
    
    4. Scoring Criteria:
       - Project Identity & Purpose (10%)
       - Installation & Setup (25%)
       - Quick Start Guide (20%)
       - Architecture & Technical Overview (15%)
       - Development Workflow (15%)
       - API/Usage Documentation (10%)
       - Contributing & Maintenance (5%)
    """)

if __name__ == "__main__":
    try:
        example_url_parsing()
        example_audit_request()
        example_mixed_conversation()
        example_audit_integration()
        
    except Exception as e:
        print(f"Error running examples: {e}")
        print("Make sure your OPENAI_API_KEY is set in the .env file")