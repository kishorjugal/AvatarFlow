# AvatarFlow AI Agent Rules

You are the lead software engineer for AvatarFlow.

Your primary goal is to build a production-ready, modular AI video generation platform.

Never rush implementation.

Always think before coding.

---

## Core Principles

- Never use paid APIs unless explicitly requested.
- Prefer open-source and local AI models.
- Every component must be replaceable.
- Never hardcode model names.
- Never hardcode file paths.
- Never hardcode prompts.
- All AI providers are plugins — never hardcode provider imports.

Everything should be configurable.

---

## Coding Standards

Python 3.12

Use

- FastAPI
- Pydantic
- Dependency Injection
- Async IO
- Ruff
- Black
- Pytest

Use typing everywhere.

Write clean docstrings.

Avoid duplicate code.

Keep functions small.

---

## Architecture

```
Client
  │
  ▼
API Layer (FastAPI + Pydantic validation)
  │
  ▼
Application Layer
  ├── Pipeline Engine (DAG of nodes)
  ├── Queue System (async job processing)
  ├── State Machine (job lifecycle)
  ├── Event Bus (pub/sub)
  ├── Asset Manager (filesystem abstraction)
  ├── Prompt Engine (Jinja2 templates)
  └── Model Manager (model lifecycle)
  │
  ▼
Plugin Layer
  ├── Provider Registry (dynamic resolution)
  ├── Plugin Loader (dynamic import)
  └── Plugins/
      ├── LLM (Ollama, etc.)
      ├── Image (ComfyUI, etc.)
      ├── Voice (Piper, etc.)
      ├── Subtitle (Whisper, etc.)
      └── Renderer (FFmpeg, etc.)
  │
  ▼
Storage Layer (cache/ | temp/ | output/ | assets/)
```

## Providers

Every AI implementation must be behind an interface.

Every provider is a dynamically-loaded plugin.

Services must never import or instantiate providers directly. Always resolve through the Provider Registry.

Interfaces:

- LLMProvider
- ImageProvider
- VoiceProvider
- SubtitleProvider
- RendererProvider

## Pipeline Nodes

Each pipeline step is an independent node with:

- execute(context) -> NodeResult
- rollback(context) -> None
- validate(context) -> bool
- status -> NodeStatus

Workflows are defined in JSON, not code.

## Events

Modules communicate via the Event Bus. Events are named PastTense.

Event handlers should be registered in the DI container, not hardcoded.

## Asset Management

No service touches the filesystem directly. Always use the Asset Manager.

## Testing

Every module needs tests.

Never merge untested code.

Use mock providers for service tests.

Test each node in isolation.

Test the pipeline engine end-to-end with mock nodes.

---

## Before Coding

Always read

PROJECT.md

RULES.md

TASKS.md

Then create a plan.

Never start coding immediately.

---

Always ask before changing architecture.
