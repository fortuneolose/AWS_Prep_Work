# AWS Backend Engineering Preparation

This repository records my preparation toward becoming a System Development Engineer at AWS, with a practical focus on backend engineering, Python fundamentals, data modeling, caching, reliability, and production-minded software development.

The current state of the repository is intentionally small. It captures an early learning session where basic Python data structures were connected to real backend engineering ideas such as stable identifiers, cache keys, request payloads, mutation safety, and service design. The goal is to grow this from simple examples into a visible engineering portfolio with tested code, documentation, backend services, and AWS deployment evidence.

## Latest Update - June 9, 2026

The repository has been reorganized from a root-level learning script and preparation log into a clearer Python project layout.

Latest changes:

- Moved the original Python learning script to `examples/AWS_Backend.py`.
- Moved the preparation log to `docs/AWS_Backend_Engineering_Preparation_Log.docx`.
- Added an importable package under `src/aws_backend_prep`.
- Added unit tests under `tests`.
- Added `pyproject.toml` for package discovery and pytest configuration.
- Added `.gitignore` for local editor history, Python caches, virtual environments, build output, and coverage files.
- Organized AWS SysDE interview PDF revisions into `docs/aws-sysde-interview-prep/current/` and `docs/aws-sysde-interview-prep/archive/`.
- Added documentation indexes under `docs/`.

## Candidate Profile

I am a recent 2:1 EECS bachelor degree holder from Maynooth University, preparing for AWS-style backend engineering roles.

My ambition is to become a System Development Engineer at AWS by building strong foundations in:

- Python programming
- Backend service design
- Data structures and algorithms
- Cloud architecture
- Distributed systems fundamentals
- Testing and production code quality
- AWS services and deployment workflows
- Engineering communication through documentation

This repository is intended to become a public record of consistent preparation, not just a collection of private notes.

## Current Repository Contents

The repository is now organized into source, tests, examples, and written notes:

| Path | Purpose |
| --- | --- |
| `src/aws_backend_prep/cache.py` | Importable cache module with functions for booking cache keys, payload sanitization, cache writes, and cache lookup. |
| `tests/test_cache.py` | Unit tests covering stable cache keys, mutation-safe sanitization, cache writes, and cache reads. |
| `examples/AWS_Backend.py` | Original learning script covering lists, tuples, dictionaries, nested request data, tuple-based cache keys, and payload sanitization. |
| `docs/AWS_Backend_Engineering_Preparation_Log.docx` | Written preparation log explaining the learning session, backend relevance, code review notes, future improvements, and interview talking points. |
| `docs/README.md` | Index for written preparation artifacts and study document folders. |
| `docs/aws-sysde-interview-prep/current/` | Latest active AWS SysDE interview preparation PDF revisions. |
| `docs/aws-sysde-interview-prep/archive/` | Earlier PDF revisions retained for reference. |
| `pyproject.toml` | Python project metadata, package discovery, and pytest configuration. |

The root is kept for repository-level files such as this README and source-control configuration.

## Current Learning Session

The first logged Python upskilling block focused on fundamentals that matter in backend systems.

The session covered:

- Lists as mutable collections
- Tuples as immutable values
- Dictionaries as key-value storage
- Nested dictionary access
- Hashability
- Tuple-based cache keys
- Request objects
- Removing redundant data from cached payloads
- The risk of mutating nested data through shallow copies

The core example was a backend-style request cache.

Instead of trying to use an entire request dictionary as a cache key, the code creates a stable tuple key from selected request fields:

```python
request_key_2 = (
    request_2["user_id"],
    request_2["flight_details"]["flight_number"],
)
```

That small pattern connects directly to production backend concerns. Stable identifiers are used in caching, idempotency, deduplication, database access patterns, and distributed systems debugging.

## Why This Matters for AWS Backend Engineering

This repository is not only about learning Python syntax. The examples are being connected to the way backend systems are designed and operated.

Important backend concepts represented by the current work include:

- **Caching:** Using stable keys to store and retrieve computed or requested data.
- **Idempotency:** Designing identifiers that help avoid duplicate writes when requests are retried.
- **DynamoDB-style thinking:** Choosing stable access patterns is similar to choosing partition and sort keys.
- **S3 object key thinking:** Predictable lookup depends on predictable key design.
- **Mutation safety:** Backend systems should avoid accidental side effects when transforming request data.
- **Debuggability:** Errors around hashability and mutation reveal weak data modeling choices.
- **Maintainability:** Moving logic into functions makes behavior easier to test and explain.

These are small examples, but they point toward the habits needed in production systems.

## Current Technical State

The repository has moved from a single learning script into a small tested Python module.

Currently present:

- A Python package under `src/aws_backend_prep`
- Cache key, sanitization, write, and lookup functions
- Unit tests under `tests`
- An original example script under `examples`
- A preparation log under `docs`
- Organized study PDF revisions under `docs/aws-sysde-interview-prep`
- Python project metadata in `pyproject.toml`
- A README explaining purpose, goals, and roadmap
- Local editor history ignored by `.gitignore`

Not yet present:

- Type checking
- Linting
- FastAPI service code
- Database integration
- Redis integration
- Docker configuration
- AWS deployment
- CI/CD pipeline

The next milestone is to harden the current module with stricter validation, type checking, linting, and a small API surface.

## Study Document Revisions

The newest active interview preparation PDFs are kept in:

```text
docs/aws-sysde-interview-prep/current/
```

Current active revisions:

- `AWS_SysDE_Complete_Interview_Prep_6.pdf`
- `AWS_SysDE_Linux_Networking_Revision_1.pdf`

Earlier revisions are retained in:

```text
docs/aws-sysde-interview-prep/archive/
```

## Immediate Improvement Plan

The next development session should harden the small module into a more production-shaped backend component.

Planned steps:

1. Add stricter request validation for missing or malformed fields.
2. Add type checking with `mypy` or `pyright`.
3. Add linting and formatting with `ruff`.
4. Expand tests to cover error cases.
5. Add a small FastAPI endpoint that uses the cache helper functions.
6. Document API behavior and expected request/response shapes.

Current structure:

```text
AWS_SDE_Prep/
  README.md
  .gitignore
  pyproject.toml
  docs/
    README.md
    AWS_Backend_Engineering_Preparation_Log.docx
    aws-sysde-interview-prep/
      README.md
      current/
        AWS_SysDE_Complete_Interview_Prep_6.pdf
        AWS_SysDE_Linux_Networking_Revision_1.pdf
      archive/
        previous PDF revisions
  examples/
    AWS_Backend.py
  src/
    aws_backend_prep/
      __init__.py
      cache.py
  tests/
    conftest.py
    test_cache.py
```

## Twelve-Week Preparation Direction

This repository is expected to grow from fundamentals into backend mini-projects.

### Weeks 1-2: Python Fundamentals to Tested Modules

- Refactor examples into functions
- Add tests
- Practice mutability, hashability, copying, and validation
- Write short engineering notes after each session

### Weeks 3-4: Backend API Basics

- Build a small FastAPI service
- Accept request payloads
- Validate input
- Cache sanitized responses
- Add structured error handling
- Document API behavior

### Weeks 5-6: Persistence and Data Modeling

- Add SQLite or PostgreSQL
- Compare cache lookup versus database lookup
- Practice schema design
- Add migrations if appropriate
- Write notes on tradeoffs

### Weeks 7-8: Caching, Logging, and Reliability

- Add Redis or a Redis-like cache layer
- Add request logging
- Add failure handling
- Practice idempotency keys
- Add basic load testing

### Weeks 9-10: Containers and Deployment

- Dockerize the backend service
- Add environment configuration
- Add a simple production-style startup path
- Prepare deployment documentation

### Weeks 11-12: AWS Deployment and Interview Evidence

- Deploy a small service to AWS
- Write an architecture document
- Create diagrams where useful
- Prepare interview stories around Ownership, Dive Deep, Learn and Be Curious, and Deliver Results
- Use GitHub history as evidence of consistent preparation

## Engineering Standards Going Forward

Each future learning session should leave behind a visible artifact.

Examples of useful artifacts:

- Code
- Tests
- README updates
- Architecture notes
- Diagrams
- API examples
- Deployment notes
- Debugging writeups
- Interview talking points

Every concept should be tied back to at least one backend engineering concern:

- Reliability
- Scalability
- Performance
- Maintainability
- Observability
- Security
- Cost
- Debuggability

This is the standard that should keep the repository from becoming a loose collection of notes.

## Interview Preparation Value

This repository can support interview preparation in two ways.

First, it builds technical fluency through repeated implementation. Concepts such as dictionaries, tuple keys, copying, request payloads, validation, and caching become easier to discuss when they have been practiced in code.

Second, it creates concrete stories. Instead of saying only that I studied Python, I can explain how I used Python data structures to model backend request caching, discovered a shallow-copy mutation issue, and planned a refactor toward tested helper functions.

Example interview talking point:

> I practiced Python dictionaries, tuples, and hashability by building a small request cache. The key lesson was that cache keys need to be stable and hashable, so a mutable request dictionary should not be used directly as a key. I used a tuple of stable request attributes instead, such as `user_id` and `flight_number`. I also learned that shallow copying a nested request can accidentally mutate the original object, which led me toward using `deepcopy` or explicit payload construction. That connects to backend engineering because stable identifiers and mutation safety matter in caching, idempotency, and distributed systems.

## How to Run the Current Python Script

From the repository root:

```powershell
python .\examples\AWS_Backend.py
```

The original script prints example data structures and a flight cache dictionary.

To run the importable cache module example:

```powershell
$env:PYTHONPATH = "src"
python -m aws_backend_prep.cache
```

To run the tests:

```powershell
python -m pytest
```

For an editable local install with test tooling:

```powershell
python -m pip install -e ".[dev]"
python -m pytest
```

## Long-Term Goal

The long-term goal is to turn this repository into a credible AWS backend engineering preparation portfolio.

By the end of the preparation arc, this repository should show:

- Consistent Git commits
- Clean Python modules
- Unit tests
- Backend API work
- Caching and persistence examples
- Docker usage
- AWS deployment evidence
- Architecture documentation
- Clear written reasoning about engineering tradeoffs

The target is not just to learn isolated tools. The target is to build the judgment, habits, and evidence expected from someone preparing seriously for an AWS System Development Engineer role.
