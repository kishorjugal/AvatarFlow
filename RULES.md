# Development Rules

Python 3.12

No paid APIs

No duplicated code

No hardcoded prompts (use Prompt Engine + Jinja2 templates)

No hardcoded paths (use Asset Manager)

No business logic inside routes (use Service Layer)

No direct provider instantiation (use Provider Registry)

No direct filesystem access (use Asset Manager)

No tight coupling (use Event Bus)

No hardcoded workflows (use Workflow JSON)

---

Use dependency injection

Use interfaces (ABCs) for all providers

Use configuration profiles (development | production | testing | offline | cloud)

Use environment variables only (no hardcoded config)

Use logging

Write tests

Follow SOLID principles

---

Every module should be replaceable

Every provider must be a plugin

Every pipeline node must implement execute() + rollback() + validate()

Production-ready code only
