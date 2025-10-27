#!/usr/bin/env python3
"""
Complete MCP Integration Example
Demonstrates how to use GitHub MCP tools with the audit agent.
"""

from agent import BasicAgent
from audit_agent import DeveloperExperienceAuditAgent
from github_mcp_handler import GitHubMCPHandler

# Sample README.md content for testing
SAMPLE_README = """
# MyAwesome Project

A comprehensive web application built with modern technologies.

## Description
This project demonstrates best practices in web development using React, Node.js, and PostgreSQL.

## Prerequisites
- Node.js 16.x or higher
- PostgreSQL 12.x or higher
- npm or yarn package manager

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/example/myawesome-project.git
   cd myawesome-project
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Set up environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your database credentials
   ```

4. Run database migrations:
   ```bash
   npm run migrate
   ```

## Quick Start

1. Start the development server:
   ```bash
   npm run dev
   ```

2. Open your browser to http://localhost:3000

3. You should see the welcome page with sample data.

## Architecture

- **Frontend**: React 18 with TypeScript
- **Backend**: Node.js with Express
- **Database**: PostgreSQL with Prisma ORM
- **Authentication**: JWT with refresh tokens

## Development

### Running Tests
```bash
npm run test
npm run test:e2e
```

### Building for Production
```bash
npm run build
npm start
```

## API Documentation
API documentation is available at `/api/docs` when running the server.

## Contributing
Please read CONTRIBUTING.md for details on our code of conduct and development process.

## License
MIT License - see LICENSE.md for details.
"""

def simulate_mcp_audit():
    """Simulate a complete MCP audit workflow."""
    print("🔍 Simulating Complete Developer Experience Audit")
    print("=" * 70)
    
    # Initialize components
    handler = GitHubMCPHandler()
    
    # Simulate the MCP workflow
    repo_url = "https://github.com/example/myawesome-project"
    
    print(f"📋 Auditing Repository: {repo_url}")
    print(f"📄 Using sample README content ({len(SAMPLE_README)} characters)")
    print("\n" + "─" * 70)
    
    # Perform the complete audit
    report = handler.perform_complete_audit(repo_url, SAMPLE_README)
    
    print(report)
    
    print("\n" + "─" * 70)
    print("✅ Audit Complete!")

def demonstrate_chat_integration():
    """Demonstrate how audit integrates with regular chat."""
    print("\n\n💬 Demonstrating Chat Integration")
    print("=" * 70)
    
    agent = BasicAgent()
    agent.add_system_message("You are a Developer Experience Audit Agent.")
    
    # Simulate user conversation
    conversations = [
        ("Hello! What can you help me with?", "regular"),
        ("audit https://github.com/example/test-repo", "audit"),
        ("What makes a good README file?", "regular"),
        ("analyze github.com/microsoft/vscode", "audit")
    ]
    
    for message, msg_type in conversations:
        print(f"\n👤 User: {message}")
        
        if msg_type == "audit":
            print("🔍 [AUDIT REQUEST DETECTED]")
        
        response = agent.chat(message)
        
        # Truncate long responses for display
        if len(response) > 300:
            response = response[:300] + "..."
        
        print(f"🤖 Agent: {response}")

def show_mcp_tool_requirements():
    """Show what MCP tools are needed for full functionality."""
    print("\n\n🔧 MCP Integration Requirements")
    print("=" * 70)
    
    requirements = {
        "Required MCP Tools": [
            "mcp_github_github_get_file_contents - Fetch README.md from repositories",
            "mcp_github_github_search_repositories - Validate repository existence (optional)"
        ],
        "Workflow Steps": [
            "1. User sends: 'audit https://github.com/owner/repo'",
            "2. Agent parses URL to extract owner/repo",
            "3. Agent calls mcp_github_github_get_file_contents(owner, repo, path='README.md')",
            "4. Agent receives README content from GitHub",
            "5. Agent evaluates content using OpenAI with structured criteria",
            "6. Agent generates formal audit report with scores and recommendations"
        ],
        "Expected Output": [
            "Structured audit report with executive summary",
            "Category breakdown with weighted scores (0-5 scale)",
            "Detailed findings: strengths, improvements, critical gaps",
            "Governance recommendation: PASS/CONDITIONAL FAIL/CRITICAL FAILURE"
        ]
    }
    
    for section, items in requirements.items():
        print(f"\n📋 {section}:")
        for item in items:
            print(f"   • {item}")

if __name__ == "__main__":
    try:
        simulate_mcp_audit()
        demonstrate_chat_integration()
        show_mcp_tool_requirements()
        
        print(f"\n\n🎯 Summary:")
        print(f"   ✅ Enhanced agent is ready for MCP integration")
        print(f"   ✅ Audit functionality implemented according to instructions.md")
        print(f"   ✅ Structured reports with governance recommendations")
        print(f"   ✅ Mixed chat and audit capabilities in single agent")
        print(f"\n   🔧 Next: Enable GitHub MCP tools for live repository access")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        print("Make sure all required files are present and OPENAI_API_KEY is set")