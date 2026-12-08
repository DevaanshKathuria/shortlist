## Database Schema

Shortlist stores recruiters, jobs, candidates and their applications, along with every AI scoring run and every recruiter decision. This document describes the tables, how they connect, and the reasoning behind the design.

```mermaid
erDiagram
    RECRUITERS ||--o{ JOBS : creates
    RECRUITERS ||--o{ DECISIONS : makes
    CANDIDATES ||--o{ APPLICATIONS : submits
    JOBS ||--o{ APPLICATIONS : receives
    APPLICATIONS ||--o{ EVALS : "is scored by"
    APPLICATIONS ||--o{ INTERVIEW_TURNS : has
    EVALS ||--o{ REQUIREMENT_SCORES : contains
    EVALS ||--o{ DECISIONS : "is reviewed in"

    RECRUITERS {
        int id PK
        string name
        string email
        timestamp created_at
    }

    CANDIDATES {
        int id PK
        string name
        string email UK
        string resume_path
        timestamp created_at
        timestamp delete_after
    }

    JOBS {
        int id PK
        int recruiter_id FK
        string title
        text requirements
        int min_score
        string status
        timestamp created_at
    }

    APPLICATIONS {
        int id PK
        int candidate_id FK
        int job_id FK
        string status
        timestamp created_at
    }

    EVALS {
        int id PK
        int application_id FK
        string kind
        string model
        float temperature
        string prompt_version
        string prompt_hash
        jsonb job_requirements_snapshot
        jsonb parsed_resume_snapshot
        jsonb retrieved_context
        float overall_score
        string ai_suggestion
        text summary
        string run_status
        timestamp created_at
    }

    REQUIREMENT_SCORES {
        int id PK
        int eval_id FK
        string requirement
        int raw_score
        int score
        string adjustment_reason
        text evidence
        text reasoning
    }

    DECISIONS {
        int id PK
        int eval_id FK
        int recruiter_id FK
        string decision
        text reason
        timestamp created_at
    }

    INTERVIEW_TURNS {
        int id PK
        int application_id FK
        int turn_number
        text question
        text answer
    }
```