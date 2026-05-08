# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Purpose

**DummyDataGenerator** is a PoC module within the larger `SampleOrderSystem` project.

**Scope (strictly limited to):** Generate dummy test data (samples, orders, inventory) and append it to a connected data file. Do not implement any other system features — those belong in other PoC modules.

The domain is a semiconductor sample order management system ("S-Semi"). Key domain terms:
- **시료 (Sample)**: semiconductor sample with ID, name, average production time, yield rate
- **주문 (Order)**: order with states RESERVED → PRODUCING/CONFIRMED → RELEASE (or REJECTED)
- **수율 (Yield rate)**: fraction of good units, e.g. 0.9 means 90 good out of 100 produced
- **실 생산량**: `ceil(부족분 / (수율 * 0.9))` — actual production quantity accounting for yield + 10% safety margin

## Development Rules

- **TDD strictly**: write failing test → minimal implementation → refactor. Never write production code before a failing test.
- **Phase-based with user approval**: divide work into phases, update PRD.md with each phase's tasks, get approval before git push.
- **Target ~100% test coverage** — use `pytest-cov` to measure.
- **Language**: Python, test framework: `pytest`.

## Commands

```bash
# Run all tests
pytest

# Run tests with coverage report
pytest --cov=. --cov-report=term-missing

# Run a single test file
pytest tests/test_<module>.py

# Run a single test by name
pytest tests/test_<module>.py::test_function_name -v
```

## Agents

Four agent definition files live in `agents/`. Use them at the indicated workflow steps:

| Agent | File | When to invoke |
|-------|------|----------------|
| `tdd-ocp-implementer` | `agents/tdd-ocp-implementer.md` | Starting implementation of a new requirement |
| `code-quality-validator` | `agents/code-quality-validator.md` | After each Red-Green-Refactor cycle completes |
| `prd-compliance-reviewer` | `agents/prd-compliance-reviewer.md` | After a phase is implemented, before user approval |
| `planning-consistency-validator` | `agents/planning-consistency-validator.md` | When planning documents have been updated |

## TDD Workflow Per Phase

```
1. Update PRD.md with the phase's tasks
2. [planning-consistency-validator] if docs were changed
3. For each requirement:
   a. [tdd-ocp-implementer] RED: write failing test
   b. GREEN: minimal production code to pass
   c. REFACTOR: clean up, apply OCP where needed
   d. [code-quality-validator] validate quality
4. [prd-compliance-reviewer] verify phase against PRD
5. Ask user for approval → git push
```

## Git Push Protocol

Each phase ends with user approval then a commit+push covering that phase's work. Do not push mid-phase without explicit approval.
