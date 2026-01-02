<!--
Sync Impact Report:
Version: 0.0.0 → 1.0.0
Change Type: Initial constitution creation for TodoZen multi-phase project
Modified Principles: All principles newly defined based on user specification
Added Sections:
  - I. Correctness First
  - II. Incremental Evolution
  - III. Simplicity & Clarity
  - IV. In-Memory First, Persistent Later
  - V. AI-Native Readiness
  - VI. Production-Grade Mindset
  - VII. Test-First Development
  - Phase-Wise Standards (I-V)
  - Global Constraints section
  - Technology Stack Constraints section
Removed Sections: None
Templates Status:
  - ✅ plan-template.md: Reviewed - Constitution Check section supports phase-based validation
  - ✅ spec-template.md: Reviewed - User scenarios align with phase-wise requirements
  - ✅ tasks-template.md: Reviewed - Independent testable tasks support phase boundaries
Follow-up TODOs: None
-->

# TodoZen Constitution

**Project**: AI-Native Multi-Phase Todo Application (Console → Web → AI → Kubernetes → Cloud)

## Core Principles

### I. Correctness First (NON-NEGOTIABLE)

Each phase MUST function correctly and independently before progressing to the next phase. No phase transition occurs until the current phase meets all success criteria.

**Requirements**:
- All functionality in current phase fully tested and working
- Success criteria explicitly defined and validated
- No known bugs or correctness issues at phase completion
- Acceptance tests written and passing before phase sign-off
- Phase boundary marked with explicit validation checkpoint

**Rationale**: TodoZen evolves through five distinct phases. A faulty foundation compromises all subsequent work. Correctness cannot be retrofitted—it must be built in from the start.

### II. Incremental Evolution

The system MUST evolve phase-by-phase without breaking previously completed functionality. Each phase adds capabilities while preserving all prior phase guarantees.

**Requirements**:
- Backward compatibility maintained across phase transitions
- Regression tests for previous phases run on every change
- Phase N functionality never depends on Phase N+1 features
- Clear interfaces and boundaries between phase-specific modules
- Migration paths documented when changes affect prior phases
- No "rip and replace" refactoring—only additive evolution

**Rationale**: TodoZen represents a learning journey and production evolution path. Breaking Phase I when building Phase III destroys the educational and architectural value of the multi-phase approach.

### III. Simplicity & Clarity

Code, specs, and architecture MUST remain understandable for developers with Python and JavaScript backgrounds. Clever solutions are rejected in favor of obvious ones.

**Requirements**:
- Standard idioms from Python and JavaScript communities
- No esoteric design patterns or frameworks without justification
- Clear naming: functions, variables, files, modules self-document their purpose
- Architecture decisions explained in plain language (ADRs required for complex choices)
- README and setup instructions enable new developers to run the system in under 30 minutes
- Maximum cognitive load: any component understandable in isolation without reading entire codebase

**Rationale**: TodoZen spans five phases and multiple technologies. If only the original author understands it, the project fails as a learning resource and maintainable system.

### IV. In-Memory First, Persistent Later

Early phases prioritize logic and behavior over persistence. Durability is introduced deliberately in later phases, not prematurely.

**Requirements**:
- **Phase I**: Pure in-memory data structures, no database, no files
- **Phase II**: Introduce persistence with SQLModel + Neon DB
- Business logic separated from persistence layer from Phase I onward
- Data access patterns designed to support both in-memory (Phase I) and persistent (Phase II+) implementations
- Interfaces abstract storage mechanism—swap implementations without changing business logic

**Rationale**: Premature persistence complicates development, obscures business logic, and adds failure modes. In-memory first enables rapid iteration, clear testing, and correct behavior before adding durability complexity.

### V. AI-Native Readiness

Design decisions MUST enable smooth integration of AI agents and chat-based interactions in Phase III. Architecture anticipates natural-language interfaces and agent-driven workflows.

**Requirements**:
- Business operations exposed as discrete, composable functions (suitable as agent tools)
- Actions deterministic and idempotent where possible
- Clear input validation and error handling (agents receive structured feedback)
- Operations auditable: who/what/when/why logged for every action
- Reversible actions where feasible (undo support)
- Intent boundaries defined: what AI can interpret vs. what requires explicit user confirmation
- System prompts and agent tool definitions maintained as code artifacts

**Rationale**: Phase III introduces AI-powered interaction. If Phase I and II aren't designed for agent integration, Phase III requires costly refactoring. AI-native design from the start ensures smooth evolution.

### VI. Production-Grade Mindset

Even prototypes MUST follow clean structure, modularity, and best practices. Early-phase code evolves into production code, not throwaway spikes.

**Requirements**:
- Proper project structure from Phase I (separation of concerns, module organization)
- Dependencies managed via standard tools (requirements.txt, package.json)
- Error handling present (no bare exceptions or unhandled promise rejections)
- Logging with consistent levels (DEBUG, INFO, WARN, ERROR)
- Configuration externalized (environment variables, config files)
- No hardcoded secrets, credentials, or environment-specific values
- Code style automated (Black for Python, Prettier for JS/TS)

**Rationale**: "Prototype" is not an excuse for sloppy code. TodoZen aims to demonstrate professional-grade development practices across all phases. Quality from day one prevents technical debt.

### VII. Test-First Development (NON-NEGOTIABLE)

Test-Driven Development (TDD) is mandatory across all phases. Tests MUST be written before implementation code and MUST fail initially.

**Requirements**:
- Tests written → User approved → Tests fail → Then implement
- Red-Green-Refactor cycle strictly enforced
- **Phase I**: Unit tests for business logic, integration tests for command flows
- **Phase II**: API contract tests, database integration tests, end-to-end UI tests
- **Phase III**: Agent tool tests, intent interpretation tests, action validation tests
- **Phase IV & V**: Deployment smoke tests, service health checks, observability validation
- Test coverage maintained at minimum 80% for critical paths
- No code merged without passing tests
- Regression suite for all previous phases run on every change

**Rationale**: TodoZen's multi-phase evolution amplifies the risk of regressions. TDD is the only reliable way to ensure correctness is preserved as complexity grows across phases.

## Phase-Wise Standards

### Phase I — In-Memory Python Console App

**Tech**: Python, Claude Code, Spec-Kit Plus

**Standards**:
- No database or file persistence; all data stored in memory
- Console-based interaction only (CLI via input/print or argparse)
- Deterministic behavior with clear command flows
- Business logic separated from input/output (separate modules for models, services, CLI)
- Spec-driven development using Spec-Kit Plus

**Constraints**:
- Python 3.11+ only
- No external storage (no files, no DB)
- No web framework
- Standard library + minimal dependencies (Pydantic for validation allowed)

**Success Criteria**:
- User can add, list, update, complete, and delete todos
- App runs reliably in a single session
- Specs fully describe expected behavior
- Unit tests cover business logic
- Integration tests cover command flows

### Phase II — Full-Stack Web Application

**Tech**: Next.js, FastAPI, SQLModel, Neon DB

**Standards**:
- RESTful API design (resources, standard HTTP verbs, status codes)
- Clear separation between frontend and backend (API contract enforced)
- Strong typing and schema validation (Pydantic models, TypeScript interfaces)
- Persistent storage with relational integrity (foreign keys, constraints)
- API documentation available (OpenAPI/Swagger auto-generated from FastAPI)

**Constraints**:
- Next.js for frontend (React, TypeScript)
- FastAPI for backend (Python, async)
- SQLModel ORM (Pydantic + SQLAlchemy)
- Neon DB as the database (PostgreSQL-compatible)

**Success Criteria**:
- Todos persist across sessions
- Full CRUD operations via web UI
- API fully documented and testable via Swagger UI
- Database migrations managed and reversible
- Phase I in-memory logic reused/adapted for persistent backend

### Phase III — AI-Powered Todo Chatbot

**Tech**: OpenAI ChatKit, Agents SDK, Official MCP SDK

**Standards**:
- Natural-language interaction for todo management
- AI agent MUST interpret intent safely and deterministically
- Clear boundary between AI reasoning (intent interpretation) and execution logic (validated actions)
- All actions auditable and reversible where possible
- Structured tool definitions for agent (JSON schemas)

**Constraints**:
- AI MUST NOT directly mutate data without validation
- System prompts and agent tools MUST be explicit and versioned
- Agent responses MUST be explainable (why did agent take action X?)
- Hallucination mitigation: agent confirms high-risk actions before execution

**Success Criteria**:
- Users can manage todos via chat (add, list, update, complete, delete)
- AI responses are accurate, explainable, and consistent
- No hallucinated operations (agent doesn't invent todos or IDs)
- Audit log captures all agent-driven actions
- Phase II web UI and API remain functional (dual interface: chat + web)

### Phase IV — Local Kubernetes Deployment

**Tech**: Docker, Minikube, Helm, kubectl-ai, kagent

**Standards**:
- Containerized services (Dockerfiles for all components)
- Declarative infrastructure (Kubernetes manifests, Helm charts)
- Environment parity with cloud deployment (Phase V preview)
- Observability and basic logging (stdout logs captured by Kubernetes)
- Health checks and readiness probes for all services

**Constraints**:
- Local Kubernetes only (Minikube)
- Helm used for deployment templates (values.yaml for configuration)
- No cloud-specific services (emulate with local alternatives)

**Success Criteria**:
- Entire system runs on Minikube (frontend, backend, database, AI agent)
- Services communicate reliably (DNS resolution, service discovery)
- One-command deployment possible (`helm install` or `make deploy`)
- Health checks confirm all services running
- Phase I-III functionality accessible via Minikube ingress

### Phase V — Advanced Cloud Deployment

**Tech**: Kafka, Dapr, DigitalOcean DOKS (Managed Kubernetes)

**Standards**:
- Event-driven architecture (Kafka for event streaming)
- Loose coupling between services (Dapr for pub/sub, service invocation, state management)
- Scalability and fault tolerance (horizontal pod autoscaling, replica sets)
- Secure configuration and secrets management (Kubernetes secrets, Dapr secret stores)
- Observability at scale (metrics, tracing, centralized logging)

**Constraints**:
- Managed Kubernetes (DigitalOcean DOKS)
- Kafka for event streaming (managed Kafka or self-hosted on DOKS)
- Dapr for service abstraction (sidecars, building blocks)

**Success Criteria**:
- System scales horizontally (load testing demonstrates autoscaling)
- Events flow reliably (todos created in UI trigger events consumed by AI agent)
- Cloud deployment mirrors local setup (Helm charts reused, environment variables differentiate)
- Zero-downtime deployments possible (rolling updates)
- All Phase I-IV functionality operational in cloud

## Global Constraints

### Code Quality

- Code MUST be readable, modular, and documented
- Function and module responsibilities clearly defined (single responsibility principle)
- No God objects or mega-functions (maximum 50 lines per function guideline)
- Type hints mandatory for Python (mypy validation), TypeScript strict mode enforced

### Phase Integrity

- No breaking changes between phases
- Phase N functionality MUST remain operational when Phase N+1 is added
- Regression tests prevent phase degradation

### Documentation

Each phase MUST include:
- **Specs**: User scenarios, requirements, success criteria (in `specs/<phase-name>/spec.md`)
- **Setup instructions**: How to run the phase (README or quickstart.md)
- **Validation steps**: How to verify success criteria met
- **Architecture decisions**: ADRs for significant choices (in `history/adr/`)

### Dependencies

- Dependencies MUST be justified and documented
- Prefer standard libraries over third-party when feasible
- No deprecated or unmaintained dependencies
- Security vulnerabilities addressed promptly (automated scanning recommended)

## Technology Stack Constraints

### Phase I
- **Language**: Python 3.11+
- **Storage**: In-memory (dict, list)
- **CLI**: argparse or simple input/print
- **Testing**: pytest
- **Development**: Claude Code, Spec-Kit Plus

### Phase II
- **Frontend**: Next.js 14+, React, TypeScript
- **Backend**: FastAPI 0.100+, Python 3.11+
- **ORM**: SQLModel
- **Database**: Neon DB (PostgreSQL-compatible)
- **Testing**: pytest (backend), Jest + React Testing Library (frontend)

### Phase III
- **AI Platform**: OpenAI ChatKit
- **Agent Framework**: Agents SDK, Official MCP SDK
- **Testing**: Agent tool unit tests, intent interpretation integration tests

### Phase IV
- **Containers**: Docker
- **Orchestration**: Minikube (local Kubernetes)
- **Deployment**: Helm
- **Observability**: kubectl, logs, basic metrics

### Phase V
- **Cloud**: DigitalOcean DOKS (Managed Kubernetes)
- **Event Streaming**: Kafka
- **Service Mesh**: Dapr
- **Observability**: Prometheus, Grafana, centralized logging (e.g., ELK or Loki)

## Governance

### Amendment Process

This constitution supersedes all other practices. Changes require:

1. Proposal with rationale and impact analysis
2. Review against current phase and multi-phase goals
3. Approval by project maintainer(s)
4. Migration plan if change affects existing phases
5. Version bump following semantic versioning:
   - **MAJOR**: Changes affecting core principles or phase boundaries
   - **MINOR**: New sections or expanded guidance
   - **PATCH**: Clarifications, typo fixes, non-semantic refinements
6. Update of dependent templates and documentation
7. Sync Impact Report updated

### Compliance Review

- All pull requests MUST verify compliance with this constitution
- Constitution violations MUST be justified in `plan.md` Complexity Tracking table
- Unjustified violations block merge
- Phase transitions MUST include constitution compliance checklist

### Version Tracking

Constitution changes tracked via:
- Version number in this document
- ADRs for governance changes (`history/adr/`)
- Sync Impact Report prepended to this file (HTML comment)

### Phase Transition Gate

Before transitioning from Phase N to Phase N+1:
1. All Phase N success criteria verified
2. Regression tests for all previous phases passing
3. Phase N documentation complete
4. Constitution compliance confirmed
5. Maintainer sign-off required

## Success Criteria (Overall Project)

- All phases build upon each other successfully
- No regression in previously completed phases
- System evolves from simple CLI to cloud-native AI application
- Architecture is explainable and reproducible
- Educational value preserved: any developer can follow the evolution from Phase I through Phase V

**Version**: 1.0.0 | **Ratified**: 2026-01-01 | **Last Amended**: 2026-01-01
