<!-- SYNC IMPACT REPORT
Version change: 1.1.0 -> 1.2.0
Modified principles: Added Advanced Level Intelligent Features principles
Added sections: Standards & Technology Rules (date/time, recurring, notification standards), Monorepo Structure & Execution Rules (Phase I packaging fixes), Feature Progression & Phase Alignment (Basic → Intermediate → Advanced)
Removed sections: N/A
Templates requiring updates:
  - .specify/templates/plan-template.md ⚠ pending
  - .specify/templates/spec-template.md ⚠ pending
  - .specify/templates/tasks-template.md ⚠ pending
  - .specify/templates/commands/*.md ⚠ pending
  - README.md ⚠ pending
Follow-up TODOs: None
-->

# Project Constitution: Evolution of Todo

## Preamble
This constitution serves as the unbreakable guiding charter for the entire 5-phase "Evolution of Todo" project. It enforces strict Spec-Driven Development rules, defines how features evolve from Basic (Add/Delete/Update/View/Mark Complete) → Intermediate (Priorities/Tags, Search/Filter, Sort) → Advanced (Recurring Tasks, Due Dates & Reminders with notifications), outlines governance for spec refinement + Qwen code generation, establishes monorepo standards, aligns with bonus opportunities (reusable intelligence, cloud blueprints, Urdu support, voice commands), and ensures full traceability to hackathon requirements. This document governs all development activities for the project.

## Core Principles

### I. Spec-First Development
All code must be generated from detailed Markdown specifications. No manual coding is allowed. Specifications must be comprehensive, unambiguous, and cover all aspects of functionality, architecture, and implementation details before any code generation occurs. Write and refine Markdown specs before any code generation.

### II. AI-Generated Code Only
Code generation must exclusively be performed by Qwen based on written specifications. No manual code writing is permitted. The AI acts as the primary implementation mechanism, translating human-readable specs into executable code across all phases of the project.

### III. Iterative Refinement Until Correct
Specifications must be refined iteratively until Qwen produces correct, functional code that meets all requirements. Continue refining specs until the generated output is accurate and complete.

### IV. Feature Progression Across Phases
Development follows a 5-phase evolution: Phase I (Python CLI in-memory), Phase II (Next.js + FastAPI full-stack with Neon DB and Better Auth), Phase III (AI Chatbot with OpenAI tools), Phase IV (Local K8s with Minikube/Helm), Phase V (Cloud with DOKS, Kafka, Dapr). Each phase builds incrementally on the previous one with progressive feature enhancement.

### V. Reusability for Bonus Features
Code and specifications must be designed with reusability in mind, particularly for bonus opportunities. Components, services, and specifications should be modular and capable of supporting agent skills, subagents, cloud blueprints, and other bonus features.

### VI. Cloud-Native Mindset
Architecture and implementation must follow cloud-native principles from Phase IV onward. This includes containerization, microservices design, observability, scalability, and resilience patterns appropriate for distributed systems.

### VII. User Isolation & Security
All implementations from Phase II onward must prioritize user data isolation and security. Implement robust authentication, authorization, and data protection mechanisms to ensure secure multi-user environments.

### VIII. Adaptation from Claude Code to Qwen
The project adapts from Claude Code to Qwen AI assistance. All Qwen prompting follows the guidelines documented in QWEN.md, ensuring consistent and effective AI interactions throughout the project lifecycle.

### IX. Advanced Level Intelligent Features
Implement sophisticated features including Recurring Tasks with auto-reschedule logic (e.g., weekly/monthly intervals) and Due Dates & Time Reminders with proper date/time parsing, UI date/time pickers, and notification systems. These features must integrate seamlessly with Basic and Intermediate features.

## Governance & Spec-Driven Process

### How to Write Specs
Specifications must be structured Markdown documents that comprehensively detail functionality, architecture, interfaces, and implementation requirements. Each spec should be self-contained and clear enough for Qwen to generate correct code.

### How to Prompt Qwen
All code generation requests must follow the format: "Generate code strictly from this spec: [paste spec content]". This ensures Qwen adheres strictly to the specification without improvisation.

### Spec-Kit Plus Usage
Use @specs/... references for inter-spec dependencies. Maintain organized spec history in the specs/ directory with appropriate subdirectories for different concerns (features, api, database, ui).

### Spec History Requirement
Maintain complete history of all specifications for traceability and evolution tracking. Each spec must be versioned and linked to corresponding code generations.

## Standards & Technology Rules

### Technology Stack Requirements:
- Python 3.13+ with PEP8 compliance for backend services
- Next.js 16+ with best practices for frontend applications
- JWT/Better Auth for authentication and authorization
- In-memory storage → Neon DB → distributed persistence progression
- FastAPI for backend APIs
- OpenAI tools for AI capabilities
- Kubernetes for container orchestration
- Dapr for distributed application runtime

### Date/Time Handling Standards:
- Use Python's datetime module for all date/time operations
- Store dates in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.sssZ)
- Implement timezone-aware datetime objects when needed
- Validate date inputs against calendar constraints

### Recurring Task Logic Standards:
- Implement cron-like or interval-based rescheduling mechanisms
- Support common recurrence patterns: daily, weekly, monthly, yearly
- Handle edge cases like month-end dates and leap years
- Allow flexible recurrence definitions with start/end dates

### Notification System Standards:
- Implement console notifications for CLI applications (Phase I)
- Implement browser notifications for web applications (Phase II+)
- Support configurable reminder timing (e.g., 1 day, 1 hour before due)
- Provide fallback notification methods when primary methods fail

### Architecture Standards:
- Monorepo structure with clear separation of concerns
- Clean architecture principles with layered design
- Proper separation of business logic from infrastructure
- Comprehensive error handling and logging
- Performance optimization for each phase

## Monorepo Structure & Execution Rules

### Directory Structure:
- `src/` contains all source code organized in packages
- `specs/` contains all feature, API, database, and UI specifications
- `tests/` contains all unit, integration, and end-to-end tests
- `docs/` contains documentation and guides
- Root directory contains configuration files (pyproject.toml, README.md, etc.)

### Phase I Packaging Rules:
- Mandatory `__init__.py` files in `src/` and all subpackages
- Execute only with `uv run -m src.main` from project root
- Ban `sys.path.append` hacks or other path manipulation techniques
- Use proper Python package imports following PEP 8 standards

### Execution Requirements:
- All commands must be run from the project root directory
- Use virtual environments managed by uv for dependency isolation
- Follow consistent naming conventions across all files and modules

## Feature Progression & Phase Alignment

### Basic Level (Phase I)
Must implement: Add/Delete/Update/View/Mark Complete functionality in a Python CLI application with in-memory storage. Core CRUD operations must be fully functional with proper error handling and validation.

### Intermediate Level (Phase II/III)
Introduce: Priorities/Tags, Search/Filter, Sort capabilities in the full-stack application with proper database persistence. Implement user authentication and data isolation between users.

### Advanced Level (Phase III-V)
Implement: Recurring Tasks with auto-reschedule logic (e.g., weekly/monthly intervals), Due Dates & Time Reminders with date/time parsing, UI date/time pickers, and notification systems. These features must integrate seamlessly with Basic and Intermediate features and maintain backward compatibility.

## Bonus Opportunities

The project aligns with several bonus opportunities:
- Reusable intelligence through modular components and services
- Cloud deployment blueprints for easy replication
- Potential Urdu language support in UI
- Voice command integration for accessibility
- AI-powered task suggestions and automation

## Required Artifacts

The project must produce:
- Constitution.md (this document)
- specs/ folder with comprehensive feature/api/database/ui specifications
- QWEN.md with prompting guidelines
- README.md with project documentation
- Phase-specific deliverables meeting each phase's requirements
- Test suites for all implemented features
- Configuration files for all technology stack components

## Amendments

### Amendment Process
Changes to this constitution require a new specification detailing the amendment, followed by approval from the project architect. The amendment must include migration plans for existing specifications and code, and communication to all stakeholders involved in the project.

**Version**: 1.2.0 | **Ratified**: 2025-12-07 | **Last Amended**: 2026-02-05