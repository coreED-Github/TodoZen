# Tasks: Phase I - In-Memory Python Console Todo App

**Input**: Design documents from `/specs/001-phase-01-console/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, quickstart.md

**Tests**: TDD is MANDATORY per TodoZen Constitution Principle VII. All test tasks included.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below use single project structure per plan.md

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project root structure with src/ and tests/ directories
- [X] T002 Initialize UV project with pyproject.toml (Python 3.13+, Pydantic 2.x, pytest 8.x, pytest-cov, mypy, black, isort)
- [X] T003 [P] Create .gitignore file for Python-specific ignores (__pycache__, .pytest_cache, .mypy_cache, *.pyc, .venv)
- [X] T004 [P] Create README.md with project overview and Phase I description
- [X] T005 [P] Configure Black formatter in pyproject.toml (line-length=100)
- [X] T006 [P] Configure isort in pyproject.toml (profile="black")
- [X] T007 [P] Configure mypy in pyproject.toml (strict mode, check src/)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

### Domain Layer Foundation

- [X] T008 Create src/domain/ directory with __init__.py
- [X] T009 Create src/domain/value_objects.py with TodoStatus enum (PENDING, COMPLETED) and TodoId type alias
- [X] T010 Create src/domain/exceptions.py with TodoNotFoundError and InvalidTodoDescriptionError classes
- [X] T011 Create src/domain/entities.py with Todo Pydantic model (id, description, status, created_at fields)

### Application Layer Foundation

- [X] T012 Create src/application/ directory with __init__.py and use_cases/ subdirectory with __init__.py
- [X] T013 Create src/application/interfaces.py with TodoRepository Protocol (add, get_by_id, list_all, update, delete methods)

### Infrastructure Layer Foundation

- [X] T014 Create src/infrastructure/ directory with __init__.py and repositories/ subdirectory with __init__.py
- [X] T015 Create src/infrastructure/repositories/in_memory_todo_repository.py with InMemoryTodoRepository class implementing TodoRepository Protocol

### CLI Layer Foundation

- [X] T016 Create src/cli/ directory with __init__.py
- [X] T017 [P] Create src/cli/renderer.py with Renderer class (print_todos, print_success, print_error methods)
- [X] T018 [P] Create src/cli/validators.py with input validation functions (validate_description, validate_id)

### Test Infrastructure

- [X] T019 Create tests/unit/domain/ directory with __init__.py
- [X] T020 [P] Create tests/unit/application/ directory with __init__.py
- [X] T021 [P] Create tests/unit/infrastructure/ directory with __init__.py
- [X] T022 [P] Create tests/integration/ directory with __init__.py
- [X] T023 Create tests/conftest.py with pytest fixtures (repository, renderer, sample_todo)

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add and View Todos (Priority: P1) 🎯 MVP

**Goal**: Users can add new todos with descriptions and view a list of all todos showing IDs, descriptions, and statuses

**Independent Test**: Launch app, add 2-3 todos with different descriptions, view list, confirm all todos appear with unique IDs and correct descriptions

### Tests for User Story 1 (TDD - Write FIRST, ensure FAIL) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T024 [P] [US1] Unit test for Todo entity creation in tests/unit/domain/test_entities.py (test_todo_creation, test_todo_default_status_pending, test_todo_timestamp)
- [ ] T025 [P] [US1] Unit test for Todo description validation in tests/unit/domain/test_entities.py (test_empty_description_raises_error, test_whitespace_description_trimmed)
- [ ] T026 [P] [US1] Unit test for TodoStatus enum in tests/unit/domain/test_value_objects.py (test_status_values, test_status_string_representation)
- [ ] T027 [P] [US1] Unit test for AddTodo use case in tests/unit/application/test_add_todo.py (test_add_todo_generates_id, test_add_todo_calls_repository, test_add_todo_validation_error)
- [ ] T028 [P] [US1] Unit test for ListTodos use case in tests/unit/application/test_list_todos.py (test_list_empty, test_list_multiple_ordered_by_created_at)
- [ ] T029 [P] [US1] Unit test for InMemoryTodoRepository.add in tests/unit/infrastructure/test_in_memory_repository.py (test_add_stores_todo, test_add_returns_todo)
- [ ] T030 [P] [US1] Unit test for InMemoryTodoRepository.list_all in tests/unit/infrastructure/test_in_memory_repository.py (test_list_all_empty, test_list_all_ordered)
- [ ] T031 [P] [US1] Integration test for add command in tests/integration/test_cli_commands.py (test_add_command_success, test_add_command_empty_description_error)
- [ ] T032 [P] [US1] Integration test for list command in tests/integration/test_cli_commands.py (test_list_command_empty, test_list_command_multiple_todos)

### Implementation for User Story 1

- [X] T033 [US1] Implement Todo entity with Pydantic validation in src/domain/entities.py (validate_description method, mark_completed method stub)
- [X] T034 [US1] Implement TodoStatus enum and TodoId type alias in src/domain/value_objects.py
- [X] T035 [US1] Implement domain exceptions in src/domain/exceptions.py (TodoNotFoundError, InvalidTodoDescriptionError)
- [X] T036 [US1] Implement InMemoryTodoRepository.add method in src/infrastructure/repositories/in_memory_todo_repository.py (store in dict by id)
- [X] T037 [US1] Implement InMemoryTodoRepository.list_all method in src/infrastructure/repositories/in_memory_todo_repository.py (return sorted by created_at)
- [X] T038 [US1] Create src/application/use_cases/add_todo.py with AddTodo use case class (generate next ID, create Todo, call repository.add)
- [X] T039 [US1] Create src/application/use_cases/list_todos.py with ListTodos use case class (call repository.list_all)
- [X] T040 [US1] Create src/cli/commands.py with AddCommand and ListCommand classes (map CLI input to use cases)
- [X] T041 [US1] Create src/cli/parser.py with CommandParser class (parse user input, route to commands)
- [X] T042 [US1] Create src/main.py with composition root (dependency injection, REPL loop, help text, exit handling)

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently (MVP complete!)

---

## Phase 4: User Story 2 - Mark Todos as Complete (Priority: P2)

**Goal**: Users can mark existing todos as complete, changing their status from pending to completed

**Independent Test**: Add 3 todos, mark 2 as complete, list all todos, verify completed todos show "completed" status while third remains "pending"

### Tests for User Story 2 (TDD - Write FIRST, ensure FAIL) ⚠️

- [ ] T043 [P] [US2] Unit test for Todo.mark_completed method in tests/unit/domain/test_entities.py (test_mark_completed_changes_status, test_mark_completed_idempotent)
- [ ] T044 [P] [US2] Unit test for CompleteTodo use case in tests/unit/application/test_complete_todo.py (test_complete_todo_success, test_complete_todo_not_found_error)
- [ ] T045 [P] [US2] Unit test for InMemoryTodoRepository.get_by_id in tests/unit/infrastructure/test_in_memory_repository.py (test_get_by_id_found, test_get_by_id_not_found)
- [ ] T046 [P] [US2] Unit test for InMemoryTodoRepository.update in tests/unit/infrastructure/test_in_memory_repository.py (test_update_existing_todo, test_update_not_found_error)
- [ ] T047 [P] [US2] Integration test for complete command in tests/integration/test_cli_commands.py (test_complete_command_success, test_complete_command_not_found, test_complete_idempotent)

### Implementation for User Story 2

- [ ] T048 [US2] Implement Todo.mark_completed method in src/domain/entities.py (return new instance with COMPLETED status)
- [ ] T049 [US2] Implement InMemoryTodoRepository.get_by_id method in src/infrastructure/repositories/in_memory_todo_repository.py (return todo or None)
- [ ] T050 [US2] Implement InMemoryTodoRepository.update method in src/infrastructure/repositories/in_memory_todo_repository.py (update dict, raise error if not found)
- [ ] T051 [US2] Create src/application/use_cases/complete_todo.py with CompleteTodo use case class (get todo, mark completed, update repository)
- [ ] T052 [US2] Add CompleteCommand to src/cli/commands.py (parse ID, call use case, handle errors)
- [ ] T053 [US2] Update CommandParser in src/cli/parser.py to route "complete" command

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Update Todo Descriptions (Priority: P3)

**Goal**: Users can update the description of existing todos without changing ID or status

**Independent Test**: Add todo "Buy milk", update to "Buy milk and bread", list todos, confirm description changed while ID and status unchanged

### Tests for User Story 3 (TDD - Write FIRST, ensure FAIL) ⚠️

- [ ] T054 [P] [US3] Unit test for Todo.update_description method in tests/unit/domain/test_entities.py (test_update_description_success, test_update_empty_description_error)
- [ ] T055 [P] [US3] Unit test for UpdateTodo use case in tests/unit/application/test_update_todo.py (test_update_todo_success, test_update_todo_not_found, test_update_todo_validation_error)
- [ ] T056 [P] [US3] Integration test for update command in tests/integration/test_cli_commands.py (test_update_command_success, test_update_command_not_found, test_update_command_empty_description)

### Implementation for User Story 3

- [ ] T057 [US3] Implement Todo.update_description method in src/domain/entities.py (return new instance with updated description)
- [ ] T058 [US3] Create src/application/use_cases/update_todo.py with UpdateTodo use case class (get todo, update description, update repository)
- [ ] T059 [US3] Add UpdateCommand to src/cli/commands.py (parse ID and description, call use case, handle errors)
- [ ] T060 [US3] Update CommandParser in src/cli/parser.py to route "update" command

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should all work independently

---

## Phase 6: User Story 4 - Delete Todos (Priority: P4)

**Goal**: Users can delete todos, removing them completely from the list

**Independent Test**: Add 3 todos, delete the second one, list todos, confirm only first and third remain

### Tests for User Story 4 (TDD - Write FIRST, ensure FAIL) ⚠️

- [ ] T061 [P] [US4] Unit test for DeleteTodo use case in tests/unit/application/test_delete_todo.py (test_delete_todo_success, test_delete_todo_not_found)
- [ ] T062 [P] [US4] Unit test for InMemoryTodoRepository.delete in tests/unit/infrastructure/test_in_memory_repository.py (test_delete_existing_todo, test_delete_nonexistent_todo)
- [ ] T063 [P] [US4] Integration test for delete command in tests/integration/test_cli_commands.py (test_delete_command_success, test_delete_command_not_found, test_delete_and_list_confirm_removed)

### Implementation for User Story 4

- [ ] T064 [US4] Implement InMemoryTodoRepository.delete method in src/infrastructure/repositories/in_memory_todo_repository.py (remove from dict, return True/False)
- [ ] T065 [US4] Create src/application/use_cases/delete_todo.py with DeleteTodo use case class (call repository.delete, handle not found)
- [ ] T066 [US4] Add DeleteCommand to src/cli/commands.py (parse ID, call use case, confirm deletion)
- [ ] T067 [US4] Update CommandParser in src/cli/parser.py to route "delete" command

**Checkpoint**: At this point, all CRUD operations (User Stories 1-4) should work independently

---

## Phase 7: User Story 5 - Exit the Application (Priority: P5)

**Goal**: Users can cleanly exit the application with a goodbye message

**Independent Test**: Perform operations (add, list, complete), execute exit command, confirm app terminates cleanly with goodbye message

### Tests for User Story 5 (TDD - Write FIRST, ensure FAIL) ⚠️

- [ ] T068 [P] [US5] Integration test for exit command in tests/integration/test_cli_commands.py (test_exit_command_terminates_cleanly)
- [ ] T069 [P] [US5] Integration test for Ctrl+C handling in tests/integration/test_app_lifecycle.py (test_keyboard_interrupt_handled_gracefully)

### Implementation for User Story 5

- [ ] T070 [US5] Implement exit handling in src/main.py (check for "exit" command, print goodbye message, break REPL loop)
- [ ] T071 [US5] Implement KeyboardInterrupt handling in src/main.py (catch Ctrl+C, print goodbye message, exit cleanly)
- [ ] T072 [US5] Add HelpCommand to src/cli/commands.py (display available commands and usage)
- [ ] T073 [US5] Update CommandParser in src/cli/parser.py to route "help" command

**Checkpoint**: All user stories (US1-US5) should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T074 [P] Add logging infrastructure in src/main.py (Python logging module, INFO level, timestamp format)
- [ ] T075 [P] Add logging calls to use cases in src/application/use_cases/ (log todo creation, updates, deletes)
- [ ] T076 [P] Improve error messages in src/cli/renderer.py (user-friendly formatting, clear instructions)
- [ ] T077 [P] Add CLI input validation in src/cli/validators.py (validate ID is positive integer, description is non-empty)
- [ ] T078 [P] Enhance Renderer output formatting in src/cli/renderer.py (add emojis, colors if terminal supports, table formatting for list)
- [ ] T079 [P] Add comprehensive docstrings to all modules (domain, application, infrastructure, cli)
- [ ] T080 Run pytest with coverage report (pytest --cov=src --cov-report=term-missing, ensure 80%+ coverage)
- [ ] T081 Run mypy type checking on src/ (mypy src/, ensure no type errors)
- [ ] T082 Run Black formatter on src/ and tests/ (black src/ tests/, ensure consistent formatting)
- [ ] T083 Run isort on src/ and tests/ (isort src/ tests/, ensure import ordering)
- [ ] T084 [P] Update README.md with usage examples, quickstart instructions, and architecture overview
- [ ] T085 Run all integration tests and verify all 13 acceptance scenarios pass

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-7)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3 → P4 → P5)
- **Polish (Phase 8)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - Shares repository with US1 but independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - Shares repository with US1/US2 but independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - Shares repository with US1/US2/US3 but independently testable
- **User Story 5 (P5)**: Can start after Foundational (Phase 2) - Minimal dependencies, focuses on app lifecycle

### Within Each User Story

- Tests (TDD) MUST be written and MUST FAIL before implementation
- Domain models before use cases
- Use cases before CLI commands
- CLI commands before parser updates
- Story complete before moving to next priority

### Parallel Opportunities

- **Setup (Phase 1)**: Tasks T003, T004, T005, T006, T007 can run in parallel (different files)
- **Foundational (Phase 2)**: Tasks T017, T018, T020, T021, T022 can run in parallel (different files)
- **User Story 1 Tests**: Tasks T024-T032 can all run in parallel (different test files)
- **User Story 2 Tests**: Tasks T043-T047 can run in parallel
- **User Story 3 Tests**: Tasks T054-T056 can run in parallel
- **User Story 4 Tests**: Tasks T061-T063 can run in parallel
- **User Story 5 Tests**: Tasks T068-T069 can run in parallel
- **Polish (Phase 8)**: Tasks T074, T075, T076, T077, T078, T079, T084 can run in parallel (different files)
- **Once Foundational phase completes, all user stories (Phase 3-7) can start in parallel** if team capacity allows

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (TDD Red phase):
Task T024: Unit test Todo entity creation
Task T025: Unit test Todo validation
Task T026: Unit test TodoStatus enum
Task T027: Unit test AddTodo use case
Task T028: Unit test ListTodos use case
Task T029: Unit test repository.add
Task T030: Unit test repository.list_all
Task T031: Integration test add command
Task T032: Integration test list command

# All tests should FAIL initially (Red phase)

# Then implement in dependency order (TDD Green phase):
Task T033-T035: Domain layer (entities, value objects, exceptions)
Task T036-T037: Infrastructure layer (repository methods)
Task T038-T039: Application layer (use cases)
Task T040-T042: Interface layer (CLI commands, parser, main)

# All tests should now PASS (Green phase)

# Refactor if needed (TDD Refactor phase)
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (Add and View)
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Run all US1 tests (9 tests: unit + integration)
6. Manual testing: Launch app, add todos, list todos, verify output
7. **MVP COMPLETE**: App can add and view todos

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → **MVP Delivery** (can demo and use!)
3. Add User Story 2 → Test independently → **Iteration 2** (now with complete functionality)
4. Add User Story 3 → Test independently → **Iteration 3** (now with update)
5. Add User Story 4 → Test independently → **Iteration 4** (full CRUD)
6. Add User Story 5 → Test independently → **Iteration 5** (polish)
7. Polish phase → **Final Delivery** (production-ready Phase I)

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together (critical path)
2. Once Foundational is done:
   - **Developer A**: User Story 1 (T024-T042, 19 tasks)
   - **Developer B**: User Story 2 (T043-T053, 11 tasks)
   - **Developer C**: User Story 3 (T054-T060, 7 tasks)
3. Stories complete and integrate independently
4. Developer who finishes first picks up User Story 4 or 5

---

## Notes

- **[P] tasks** = different files, no dependencies on incomplete tasks
- **[Story] label** = maps task to specific user story for traceability
- Each user story is independently completable and testable
- **TDD MANDATORY**: Write tests FIRST, ensure they FAIL, then implement (Red-Green-Refactor)
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Tests run continuously during development (pytest in watch mode recommended)
- Constitution Principle VII: "Tests written → User approved → Tests fail → Then implement"
- **Total Tasks**: 85 tasks
  - Setup: 7 tasks
  - Foundational: 16 tasks
  - User Story 1: 19 tasks (9 tests + 10 implementation)
  - User Story 2: 11 tasks (5 tests + 6 implementation)
  - User Story 3: 7 tasks (3 tests + 4 implementation)
  - User Story 4: 7 tasks (3 tests + 4 implementation)
  - User Story 5: 6 tasks (2 tests + 4 implementation)
  - Polish: 12 tasks
- **Test Coverage Target**: 80%+ for critical paths (domain, application, infrastructure)
- **Expected Timeline**: MVP (US1) = 1-2 days, Full Phase I = 3-5 days (single developer)

---

## Task Validation Checklist

✅ All tasks follow format: `- [ ] [TaskID] [P?] [Story?] Description with file path`
✅ Tasks organized by user story (Phase 3-7)
✅ Each user story has independent test criteria
✅ TDD enforced: tests before implementation in each story
✅ Foundational phase clearly marked as blocking
✅ Dependencies documented (story completion order)
✅ Parallel opportunities identified (35+ tasks can run in parallel)
✅ File paths included in task descriptions
✅ Story labels ([US1], [US2], etc.) present for user story tasks
✅ MVP scope clearly defined (User Story 1 only)
