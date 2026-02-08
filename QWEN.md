# QWEN Prompt Instructions for Evolution of Todo Project

## Purpose
This document provides instructions for using Qwen to generate code for the "Evolution of Todo" project based on specifications.

## General Prompting Strategy
When using Qwen to generate code for this project:

1. **Reference Specifications**: Always paste the relevant specification document content when requesting code generation
2. **Specify Language**: Explicitly mention Python 3.13+ for Phase I implementations
3. **Mention Constraints**: Remind Qwen about the in-memory storage requirement for Phase I
4. **Request Tests**: Ask for accompanying unit tests with each code generation request

## Sample Prompt Template
```
Generate Python code for the CLI Todo application based on the following specification:

[Paste specification content here]

Requirements:
- Use Python 3.13+
- Store data in memory only (no file/database persistence)
- Implement proper error handling
- Follow PEP8 style guidelines
- Include classes for Task and TodoList as specified
- Create a CLI loop for user interaction
- Include unit tests for all major functionality
```

## Phase-Specific Instructions

### Phase I: In-Memory Python Console App
- Focus on CLI implementation
- Use only built-in Python libraries
- Implement Task and TodoList classes as specified
- Create a numbered menu-driven interface (1-9 options)
- Ensure proper error handling and validation
- Mandatory `__init__.py` files in `src/` and all subpackages
- Execute only with `uv run -m src.main` from project root
- No `sys.path.append` hacks or other path manipulation techniques

### Phase II: Full-Stack Web Application
- Use Next.js 16+ with App Router for frontend
- Use FastAPI and SQLModel for backend
- Integrate with Neon Serverless PostgreSQL
- Implement Better Auth with JWT for authentication
- Follow modern web development best practices
- Ensure responsive design

### Phase III: AI-Powered Todo Chatbot
- Integrate OpenAI ChatKit
- Use OpenAI Agents SDK
- Implement Official MCP SDK if applicable
- Create natural language interface for todo management
- Implement AI-powered suggestions and automation

### Phase IV: Local Kubernetes Deployment
- Containerize applications with Docker
- Deploy to Minikube locally
- Create Helm charts for deployment
- Use kubectl-ai and kagent for enhanced kubectl functionality
- Ensure proper service discovery and networking

### Phase V: Advanced Cloud Deployment
- Deploy to DigitalOcean Kubernetes (DOKS)
- Integrate Kafka for messaging
- Use Dapr for distributed application runtime
- Implement production-grade monitoring and observability

## Quality Checks
After each code generation:
1. Verify that all specification requirements are met
2. Check that error handling is implemented
3. Confirm that tests cover all major functionality
4. Ensure the code follows Python best practices
5. Validate proper adherence to packaging rules (especially `__init__.py` files)

## Bonus Feature Implementation
When implementing bonus features:
1. Reusable Intelligence via Claude Code Subagents and Agent Skills
2. Cloud-Native Blueprints via Agent Skills
3. Multi-language Support – Urdu in chatbot
4. Voice Commands – Voice input for todo commands

## Submission Requirements
Remember to structure code to support:
- GitHub repository with clean commit history
- Vercel deployment for Phase II+
- Demo video creation (<90 seconds)
- Proper documentation in README.md