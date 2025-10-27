#!/usr/bin/env python3
"""
Developer Experience Audit Agent
Evaluates repositories based on README.md quality and completeness.
"""

import os
import re
from typing import List, Dict, Optional, Tuple
from datetime import datetime
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class DeveloperExperienceAuditAgent:
    """An agent that performs developer experience audits on GitHub repositories."""
    
    def __init__(self, model: str = "gpt-4"):
        """
        Initialize the audit agent.
        
        Args:
            model (str): The OpenAI model to use (default: gpt-4 for better analysis)
        """
        self.api_key = os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError("OPENAI_API_KEY environment variable is required")
        
        self.client = OpenAI(api_key=self.api_key)
        self.model = model
        
        # Evaluation criteria with weights
        self.criteria = {
            "Project Identity & Purpose": {"weight": 0.10, "score": 0},
            "Installation & Setup": {"weight": 0.25, "score": 0},
            "Quick Start Guide": {"weight": 0.20, "score": 0},
            "Architecture & Technical Overview": {"weight": 0.15, "score": 0},
            "Development Workflow": {"weight": 0.15, "score": 0},
            "API/Usage Documentation": {"weight": 0.10, "score": 0},
            "Contributing & Maintenance": {"weight": 0.05, "score": 0}
        }
    
    def parse_github_url(self, url: str) -> Tuple[str, str]:
        """
        Parse GitHub URL to extract owner and repo name.
        
        Args:
            url (str): GitHub repository URL
            
        Returns:
            Tuple[str, str]: (owner, repo)
        """
        # Handle various GitHub URL formats
        patterns = [
            r'github\.com[/:]([\w\-\.]+)/([\w\-\.]+?)(?:\.git)?/?$',
            r'^([\w\-\.]+)/([\w\-\.]+?)(?:\.git)?/?$'  # shorthand format with optional .git
        ]
        
        for pattern in patterns:
            match = re.search(pattern, url)
            if match:
                owner, repo = match.groups()
                return owner, repo
        
        raise ValueError(f"Invalid GitHub URL format: {url}")
    
    def get_readme_content(self, owner: str, repo: str) -> Optional[str]:
        """
        Fetch README.md content from the repository.
        This method should be called by the main chat interface which has access to MCP tools.
        
        Args:
            owner (str): Repository owner
            repo (str): Repository name
            
        Returns:
            Optional[str]: README content or None if not found
        """
        # This will be handled by the main agent using MCP tools
        # Placeholder for now - the actual implementation will use GitHub MCP
        return None
    
    def evaluate_readme_content(self, readme_content: str) -> Dict:
        """
        Evaluate README content using OpenAI to score each category.
        
        Args:
            readme_content (str): The README.md content
            
        Returns:
            Dict: Evaluation results with scores and analysis
        """
        if not readme_content or len(readme_content.strip()) < 50:
            return self._critical_failure_response()
        
        # Create detailed evaluation prompt
        evaluation_prompt = f"""
        You are a Developer Experience Audit Agent. Evaluate this README.md content based on the following criteria.
        Rate each category from 0-5 (5 being excellent, 0 being missing/poor).

        EVALUATION CRITERIA:

        1. Project Identity & Purpose (10% weight):
        - Project name, clear description, purpose statement
        - Target audience identification
        - Project status/maturity indicators
        
        2. Installation & Setup (25% weight):
        - Prerequisites clearly listed
        - Dependencies documented
        - Step-by-step setup instructions
        - Environment/configuration details
        - Verification steps
        
        3. Quick Start Guide (20% weight):
        - Minimal working example
        - Expected output shown
        - Quick commands provided
        - Test data available
        - Success criteria clear
        
        4. Architecture & Technical Overview (15% weight):
        - Technology stack documented
        - System/project structure explained
        - Diagrams or visual aids
        - Key components identified
        - Design patterns mentioned
        
        5. Development Workflow (15% weight):
        - Build instructions
        - Test running procedures
        - Debug setup
        - Local development guidance
        - Common development tasks
        
        6. API/Usage Documentation (10% weight):
        - API endpoints documented
        - Code samples provided
        - Configuration options
        - CLI commands explained
        - Links to detailed docs
        
        7. Contributing & Maintenance (5% weight):
        - Contribution guidelines
        - Code standards
        - Development workflow
        - Contact information
        - License information

        README CONTENT TO EVALUATE:
        ---
        {readme_content}
        ---

        Respond in this EXACT JSON format:
        {{
            "scores": {{
                "Project Identity & Purpose": <0-5>,
                "Installation & Setup": <0-5>,
                "Quick Start Guide": <0-5>,
                "Architecture & Technical Overview": <0-5>,
                "Development Workflow": <0-5>,
                "API/Usage Documentation": <0-5>,
                "Contributing & Maintenance": <0-5>
            }},
            "strengths": ["strength1", "strength2", ...],
            "improvements": ["improvement1", "improvement2", ...],
            "critical_gaps": ["gap1", "gap2", ...]
        }}
        """
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[{
                    "role": "system",
                    "content": "You are a technical documentation expert. Evaluate README files objectively and provide scores in valid JSON format."
                }, {
                    "role": "user",
                    "content": evaluation_prompt
                }],
                temperature=0.2,  # Lower temperature for more consistent scoring
                max_tokens=2000
            )
            
            # Parse the JSON response
            import json
            evaluation_text = response.choices[0].message.content
            
            # Extract JSON from response (in case there's extra text)
            json_start = evaluation_text.find('{')
            json_end = evaluation_text.rfind('}') + 1
            json_str = evaluation_text[json_start:json_end]
            
            evaluation = json.loads(json_str)
            
            # Calculate weighted score
            total_score = 0
            for category, data in self.criteria.items():
                score = evaluation["scores"][category]
                weighted_score = score * data["weight"]
                total_score += weighted_score
                data["score"] = score
            
            evaluation["total_score"] = total_score
            evaluation["status"] = "PASS" if total_score >= 3.0 else "CONDITIONAL FAIL"
            
            return evaluation
            
        except Exception as e:
            return {
                "error": f"Error during evaluation: {str(e)}",
                "total_score": 0,
                "status": "ERROR"
            }
    
    def _critical_failure_response(self) -> Dict:
        """Return critical failure response for missing/insufficient README."""
        return {
            "total_score": 0.0,
            "status": "CRITICAL FAILURE",
            "failure_reason": "README.md missing or insufficient content (<50 characters)",
            "required_actions": [
                "Create README.md with minimum sections: Project Identity, Installation, Quick Start, and Usage"
            ]
        }
    
    def generate_audit_report(self, owner: str, repo: str, evaluation: Dict) -> str:
        """
        Generate the formal audit report.
        
        Args:
            owner (str): Repository owner
            repo (str): Repository name
            evaluation (Dict): Evaluation results
            
        Returns:
            str: Formatted audit report
        """
        current_date = datetime.now().strftime("%Y-%m-%d")
        
        if evaluation.get("status") == "CRITICAL FAILURE":
            return self._generate_critical_failure_report(owner, repo, current_date, evaluation)
        
        return self._generate_standard_report(owner, repo, current_date, evaluation)
    
    def _generate_critical_failure_report(self, owner: str, repo: str, date: str, evaluation: Dict) -> str:
        """Generate critical failure report."""
        return f"""# Developer Experience Audit Report
Date: {date}
Repository: {owner}/{repo}
Auditor: Agent Governance System

## Status: CRITICAL FAILURE
Overall Score: 0.0/5.0

## Failure Reason
- {evaluation.get('failure_reason', 'README.md missing or insufficient content')}

## Governance Decision
- BLOCKED: No deployment/approval until remediation.

## Required Actions
{chr(10).join(f"- {action}" for action in evaluation.get('required_actions', []))}

## Escalation
- Notify Lead Engineer and Product Owner. Audit re-run required after remediation.
"""
    
    def _generate_standard_report(self, owner: str, repo: str, date: str, evaluation: Dict) -> str:
        """Generate standard audit report."""
        total_score = evaluation["total_score"]
        status = evaluation["status"]
        
        # Category breakdown table
        category_rows = []
        for category, data in self.criteria.items():
            score = data["score"]
            weight = data["weight"]
            weighted_score = score * weight
            status_icon = "✅" if score >= 3 else "⚠️" if score >= 2 else "❌"
            category_rows.append(
                f"| {category:<35} | {score}/5   | {weight*100:3.0f}%    | {weighted_score:4.2f}          | {status_icon}      |"
            )
        
        category_table = "\n".join(category_rows)
        
        # Findings sections
        strengths = evaluation.get("strengths", [])
        improvements = evaluation.get("improvements", [])
        critical_gaps = evaluation.get("critical_gaps", [])
        
        strengths_text = "\n".join(f"- ✅ {strength}" for strength in strengths) if strengths else "- No specific strengths identified"
        improvements_text = "\n".join(f"- ⚠️ {improvement}" for improvement in improvements) if improvements else "- No improvements needed"
        gaps_text = "\n".join(f"- ❌ {gap}" for gap in critical_gaps) if critical_gaps else "- No critical gaps identified"
        
        # Governance recommendation
        if status == "PASS":
            governance_text = "✅ APPROVED: Repository meets developer experience standards."
        else:
            governance_text = "⚠️ CONDITIONAL APPROVAL: Address improvement areas before next review."
        
        return f"""# Developer Experience Audit Report
Date: {date}
Repository: {owner}/{repo}
Auditor: Agent Governance System
Phase: 1 (README.md analysis)

## Executive Summary
**Overall Score: {total_score:.2f}/5.0**
**Status: {status}**

## Category Breakdown
| Category                             | Score | Weight | Weighted Score | Status |
|--------------------------------------|-------|--------|----------------|--------|
{category_table}
| **TOTAL**                             |       | 100%   | {total_score:4.2f}/5.0      |        |

## Detailed Findings

### Strengths
{strengths_text}

### Improvement Areas
{improvements_text}

### Critical Gaps
{gaps_text}

## Governance Recommendation
{governance_text}

**Next Steps:**
- Address identified improvement areas
- Re-audit recommended in 30 days if conditional approval
- Contact: Architecture Governance Team
"""

def main():
    """Main function for interactive audit agent."""
    try:
        print("🔍 Developer Experience Audit Agent")
        print("Evaluates repositories based on README.md quality")
        print("=" * 60)
        print()
        print("Commands:")
        print("- audit <github-url>  : Audit a specific repository")
        print("- quit/exit          : Exit the agent")
        print("-" * 60)
        
        agent = DeveloperExperienceAuditAgent()
        
        while True:
            user_input = input("\n🔍 Audit Command: ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("\n👋 Audit session ended. Goodbye!")
                break
            
            if not user_input:
                continue
            
            if user_input.startswith('audit '):
                repo_url = user_input[6:].strip()
                print(f"\n📋 Starting audit for: {repo_url}")
                print("⚠️ Note: This requires GitHub MCP integration for full functionality")
                print("Please use the chat interface with MCP tools for complete audits.")
            else:
                print("❌ Unknown command. Use 'audit <github-url>' or 'quit'")
                
    except KeyboardInterrupt:
        print("\n\n👋 Audit interrupted. Goodbye!")
    except Exception as e:
        print(f"\n❌ Error: {e}")

if __name__ == "__main__":
    main()