# Developer Experience Audit Agent Instructions
Version: 1.0
Last Updated: 2025-10-27

Objective:
Evaluate a repository's developer experience based solely on the quality and completeness of its README.md file, as part of Phase 1 of the Architecture Governance process.

## Audit Workflow

1. Clone or access the repository specified.
2. Locate the README.md file at the repository root.

   a. IF README.md is missing or contains fewer than 50 characters:
      - Assign score: 0/5 (CRITICAL FAILURE)
      - Status: BLOCKED
      - Output report with "CRITICAL FAILURE" reason and required remediation steps. 
      - Exit audit.

   b. IF README.md exists and is sufficient:
      - Proceed to category scoring below.

---

## README.md Evaluation Criteria & Weights

1. Project Identity & Purpose (10%)
   - Project name, description, purpose, status, and audience
2. Installation & Setup (25%)
   - Prerequisites, dependencies, detailed setup steps, environment/config instructions, verification
3. Quick Start Guide (20%)
   - Minimal working example, actual output, quick commands, test data, success criteria
4. Architecture & Technical Overview (15%)
   - Tech stack, system/project structure, diagrams, key components, design patterns, integrations
5. Development Workflow (15%)
   - Build/test/debug instructions, local dev setup, common dev tasks, hot reload/watch modes
6. API/Usage Documentation (10%)
   - API endpoints, code samples, configuration, CLI commands, links to detailed docs
7. Contributing & Maintenance (5%)
   - Contribution guide, code standards, workflow, contacts, license, changelog

*Rate each category 0-5. Calculate final score by weights.*

---

## Scoring & Governance

- Assign overall score (weighted average, 0 – 5).
- If overall score is <3.0: Status = CONDITIONAL FAIL, remediation required before approval.

---

## Report Output Format

### PASS/CONDITIONAL PASS Template

    # Developer Experience Audit Report
    Date: [YYYY-MM-DD]
    Repository: [org/repo]
    Auditor: Agent Governance System
    Phase: 1 (README.md analysis)

    ## Executive Summary
    [Score, status, governance decision]

    ## Category Breakdown
    | Category                             | Score | Weight | Weighted Score | Status |
    |-------------------------------------- |-------|--------|---------------|--------|
    | Project Identity & Purpose            | x/5   | 10%    | x.xx          |        |
    | Installation & Setup                  | x/5   | 25%    | x.xx          |        |
    | Quick Start Guide                     | x/5   | 20%    | x.xx          |        |
    | Architecture & Technical Overview     | x/5   | 15%    | x.xx          |        |
    | Development Workflow                  | x/5   | 15%    | x.xx          |        |
    | API/Usage Documentation               | x/5   | 10%    | x.xx          |        |
    | Contributing & Maintenance            | x/5   | 5%     | x.xx          |        |
    | **TOTAL**                             |       | 100%   | x.xx/5.0      |        |

    ## Detailed Findings
    - ✅ Strengths
    - ⚠️ Improvement Areas (with recommended actions)
    - ❌ Critical Gaps

    ## Governance Recommendation
    [Approval conditions, Required action items, Next review date, Assignment]

---

### CRITICAL FAILURE Template

    # Developer Experience Audit Report
    Date: [YYYY-MM-DD]
    Repository: [org/repo]
    Auditor: Agent Governance System

    ## Status: CRITICAL FAILURE
    Overall Score: 0.0/5.0

    ## Failure Reason
    - README.md missing or insufficient content (<50 chars).

    ## Governance Decision
    - BLOCKED: No deployment/approval until remediation.

    ## Required Actions
    - Create README.md with minimum sections: Project Identity, Installation, Quick Start, and Usage.

    ## Escalation
    - Notify Lead Engineer and Product Owner. Audit re-run required after remediation.

---

# End of Instructions
