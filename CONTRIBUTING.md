# Contributing to AvatarFlow

## Branch Naming

All branches must follow this naming convention:

```
{type}/{description}
```

| Type | When to use |
|---|---|
| `feat/` | New feature or node |
| `fix/` | Bug fix |
| `refactor/` | Code restructuring with no feature change |
| `docs/` | Documentation only |
| `test/` | Adding or updating tests |
| `chore/` | Build, config, CI, dependencies |
| `plugin/` | New provider plugin |

Examples:

```
feat/lipsync-node
fix/provider-timeout-handling
refactor/asset-manager-cleanup
docs/api-versioning
test/pipeline-engine-edge-cases
chore/docker-compose-redis
plugin/elevenlabs-provider
```

Use lowercase. Separate words with hyphens. Keep descriptions short.

---

## Commit Message Convention

AvatarFlow uses **Conventional Commits**.

### Format

```
<type>(<scope>): <short summary>

<body (optional)>

<footer (optional)>
```

### Types

| Type | Meaning |
|---|---|
| `feat` | New feature, node, provider, or capability |
| `fix` | Bug fix |
| `refactor` | Code change with no behavior change |
| `docs` | Documentation only |
| `test` | Adding or fixing tests |
| `chore` | Build, CI, dependencies, config |
| `perf` | Performance improvement |
| `style` | Formatting, linting (no logic change) |
| `revert` | Revert a previous commit |

### Scopes

| Scope | When to use |
|---|---|
| `pipeline` | Pipeline engine, nodes, workflow JSON |
| `queue` | Queue system, job lifecycle |
| `state` | State machine |
| `events` | Event bus |
| `asset` | Asset manager |
| `prompt` | Prompt engine, templates |
| `model` | Model manager |
| `registry` | Provider registry, plugin loader |
| `provider` | Specific provider interface |
| `plugin` | Specific plugin (add `:plugin-name`) |
| `api` | API routes, schemas |
| `config` | Configuration, profiles |
| `security` | Security, validation |
| `docker` | Docker, docker-compose |
| `ci` | CI/CD, GitHub Actions |
| `docs` | Documentation |

### Examples

```
feat(pipeline): add ScriptNode for script generation

feat(plugin): add ollama LLM provider

fix(queue): handle job cancellation during active render

refactor(asset): replace os.path with pathlib

docs(api): add v1 endpoint reference

test(pipeline): validate node rollback on failure

chore(docker): add redis service to compose
```

### Rules

- Use the imperative mood ("add" not "added" or "adds")
- Do not capitalize the first letter after `<type>(<scope>): `
- No period at the end of the summary line
- Summary line must be 72 characters or less
- Body (if present) must wrap at 72 characters
- Reference issues and pull requests in the footer: `Closes #123`
- Breaking changes: append `!` after type/scope: `feat!(api): remove v1 health endpoint`

---

## Code Review Checklist

Every pull request must satisfy all applicable checks before merging.

### Architecture

- [ ] Does the code follow the layered architecture? (API → Service → Registry → Provider)
- [ ] Are AI providers loaded through the Provider Registry? (no direct instantiation)
- [ ] Is filesystem access going through the Asset Manager? (no raw file I/O)
- [ ] Are providers behind an ABC interface? (no concrete class coupling)
- [ ] Are cross-module calls using the Event Bus? (no direct service-to-service calls)
- [ ] Is the pipeline node implementing execute(), rollback(), validate(), status?

### Correctness

- [ ] Are inputs validated with Pydantic?
- [ ] Are errors handled and propagated via custom exceptions?
- [ ] Are async operations properly awaited?
- [ ] Are temp files cleaned up on failure?
- [ ] Are all model names, paths, and prompts configurable (no hardcoding)?

### Quality

- [ ] Does the code pass Ruff with no warnings?
- [ ] Is the code formatted with Black?
- [ ] Are there docstrings on public methods?
- [ ] Are functions under 50 lines? (exceptions require justification)
- [ ] Is there no duplicated code?
- [ ] Are variables and functions named descriptively?

### Testing

- [ ] Are there unit tests for the new code?
- [ ] Do tests use mock providers instead of real AI models?
- [ ] Do node tests validate execute(), rollback(), and validate()?
- [ ] Do all tests pass?
- [ ] Is test coverage maintained or improved?

### Security

- [ ] Are file paths sanitized against traversal attacks?
- [ ] Are uploaded file types validated against a whitelist?
- [ ] Are shell commands (FFmpeg) using sanitized arguments?
- [ ] Are secrets and API keys in environment variables only?
- [ ] Are temp directories randomized per job?

### Documentation

- [ ] Are new API endpoints documented?
- [ ] Are new config values added to .env.example?
- [ ] Are new providers registered in docs/STACK.md?
- [ ] Are new ADRs added to docs/DECISIONS.md for architectural changes?
- [ ] Are prompt templates stored in prompts/, not in Python code?

---

## Pull Request Template

```markdown
## Description

<!-- Describe the change and motivation. Link related issues. -->

Closes #

## Type of Change

- [ ] feat (new feature or node)
- [ ] fix (bug fix)
- [ ] refactor (no behavior change)
- [ ] docs (documentation)
- [ ] test (testing)
- [ ] chore (build, CI, config)
- [ ] plugin (new provider plugin)

## Checklist

- [ ] I have read CONTRIBUTING.md
- [ ] My code follows the project's architecture patterns
- [ ] My code passes Ruff linting and Black formatting
- [ ] I have added tests that prove my change works
- [ ] All existing and new tests pass
- [ ] I have updated documentation if needed
- [ ] I have updated .env.example for new config values
- [ ] I have added ADRs if the architecture changed
- [ ] I have not hardcoded any model names, paths, or prompts

## Testing

<!-- Describe how you tested this change -->

## Screenshots / Logs

<!-- If applicable -->
```

---

## Testing Requirements

### General

- Every module must have tests
- Never merge untested code
- Tests must pass before merging

### Service Tests

- Use mock providers (never call real AI models)
- Test success and failure paths
- Test input validation
- Test state transitions

### Node Tests

- Test execute() with valid context
- Test execute() with invalid context (expect failure)
- Test rollback() cleans up correctly
- Test validate() returns correct boolean
- Test node in isolation (mock dependencies)

### Pipeline Tests

- Test full pipeline with mock nodes
- Test pipeline failure mid-execution
- Test pipeline rollback on node failure
- Test workflow JSON parsing

### API Tests

- Test all endpoints (200, 400, 404, 500)
- Test input validation errors
- Test job lifecycle (create, status, cancel)
- Test responses match schemas

### Provider Tests

- Test interface contract compliance
- Test plugin loading from manifest
- Test configuration override

---

## Documentation Update Rules

- Every new feature must include documentation before merge
- API changes require endpoint documentation
- New config values must be added to `.env.example`
- New providers must be listed in `docs/STACK.md`
- New nodes must be listed in `docs/PIPELINE.md`
- Architecture changes require new ADRs in `docs/DECISIONS.md`
- Documentation-only PRs are allowed and encouraged
- Outdated documentation is considered a bug

---

## Architecture Change Approval Rules

Architecture changes require explicit approval before implementation.

### What counts as an architecture change

- Adding or removing a layer
- Changing the dependency direction between modules
- Adding a new module that crosses layer boundaries
- Changing the provider resolution mechanism
- Adding a database or external storage system
- Changing the pipeline execution model
- Changing the event bus pattern
- Adding authentication or authorization
- Changing configuration profile structure
- Adding any paid API or external service dependency

### Process

1. Open an issue describing the proposed change
2. Update `docs/DECISIONS.md` with a new ADR
3. Tag the ADR number in the issue
4. Wait for approval before writing any code
5. Reference the ADR in the pull request

### Principles for decision

- Does the change maintain replaceability of every component?
- Does the change introduce hardcoded values?
- Does the change work offline?
- Does the change preserve the plugin architecture?
- Does the change add unnecessary database or external dependencies?

If the answer to any of these is "no," the change must be redesigned.
