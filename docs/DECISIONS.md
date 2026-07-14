# Architectural Decisions

## ADR-001

Use Provider Pattern.

Reason:

Every AI model should be replaceable.

---

## ADR-002

Business logic must never know which AI model is being used.

---

## ADR-003

Every AI model is wrapped by a Provider.

---

## ADR-004

Rendering is independent from AI generation.

---

## ADR-005

Prompt templates are stored in files (Jinja2).

---

## ADR-006

Every module exposes interfaces only.

---

## ADR-007

Future mobile app communicates only through REST API.

---

## ADR-008

No paid APIs in MVP.

---

## ADR-009

Support Windows first. Linux later.

---

## ADR-010

Everything must be configurable.

---

## ADR-011

No database for MVP.

Use JSON files for job metadata. Add SQLite when stable, PostgreSQL + Redis when multi-user.

---

## ADR-012

All AI providers must be plugins.

Providers are self-contained directories under `plugins/providers/`. Adding a new provider requires zero core code changes. Each plugin declares its capabilities in a `plugin.json` manifest.

---

## ADR-013

Services resolve providers through a Provider Registry.

No service calls `OllamaProvider()` directly. Services request `LLMProvider` from the registry. The registry loads the correct plugin based on configuration.

---

## ADR-014

Pipeline is a configurable DAG, not hardcoded logic.

The pipeline is defined in Workflow JSON files. Nodes can be added, removed, or reordered without changing Python code. Each node implements execute(), rollback(), validate(), and status.

---

## ADR-015

Modules communicate via an internal Event Bus.

Instead of direct cross-module calls, modules emit and subscribe to events. This prevents circular dependencies and allows future extensibility without modifying existing code.

---

## ADR-016

No service touches the filesystem directly.

All file I/O goes through the Asset Manager. This includes reading, writing, and deleting generated assets, cache files, and temporary files. The Asset Manager handles cleanup, validation, and path management.

---

## ADR-017

Configuration is profile-aware.

The application supports `development`, `production`, `testing`, `offline`, and `cloud` profiles. Profile is selected via `APP_ENV`. Each profile inherits from `base` and overrides specific settings.

---

## ADR-018

Every Job has a formal state machine.

States: WAITING, CREATED, RUNNING, COMPLETED, FAILED, RETRYING, CANCELLED. State transitions are explicit and logged. The state machine is the single source of truth for job lifecycle.

---

## ADR-019

Model weights are managed by a Model Manager.

The Model Manager handles download, verification, version tracking, health checks, and local path resolution. No provider or service manages models directly.

---

## ADR-020

Prompts support versioning, language variants, and style variants.

Prompt directory structure: `prompts/{version}/{language}/{style}/{template}.j2`. The Prompt Engine selects the right template based on pipeline config. No prompt string exists in Python code.

---

## ADR-021

API versioning is URL-based.

Current: `/api/v1/`. Breaking changes go to `/api/v2/`. Deprecation period: 2 releases with warning headers. No version in request body.

---

## ADR-022

Security is layered, not bolted on.

Input validation at API boundary. File type validation in Asset Manager. Path traversal prevention in all path operations. Rate limiting hooks (pluggable). Safe temp directories (randomized, scoped to job).

---

## ADR-023

Queue system supports parallel execution from the start.

Even though MVP is single-user, the queue architecture supports multiple workers, job cancellation, job resumption, and priority queuing. The API and state machine are designed for concurrent jobs.

---

## ADR-024

Event names follow PastTense naming convention.

Events are named `ActionCompleted` (e.g., `ScriptGenerated`, `RenderCompleted`). This makes event handlers read naturally: `on_script_generated()`, `on_render_completed()`.

---

## ADR-025

Workflow definitions are JSON files, not code.

A Workflow JSON defines the pipeline nodes and per-node configuration. This enables non-developers to modify the pipeline and makes future lip-sync, avatar, or upload nodes drop-in additions.

---

## ADR-026

Provider metadata uses typed enums, not string bags.

CapabilityType enum enforces that every capability maps to a known category. HealthStatus enum makes health checks structurally typed. ProviderCapability includes structured fields (formats, resolutions, languages, streaming/batch/offline flags) instead of a flat name+description. This enables capability-based provider resolution, health aggregation, and registry filtering without string matching.

---

## ADR-027

Factory validates providers at creation time, not registration time.

Validation at creation (class implements Provider, metadata type matches, capabilities non-empty) catches configuration errors at the point of use, not when the registry is populated. This allows the registry to hold provider classes that may be temporarily incomplete during plugin setup, while still catching errors before any service receives a broken provider.
