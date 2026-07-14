# AvatarFlow Architecture

## Overview

AvatarFlow is a modular, plugin-driven AI video generation platform. Every component is replaceable, every provider is a plugin, and the pipeline is driven by a configurable workflow engine.

---

## Architecture Diagram

```mermaid
graph TB
    subgraph Client["Client Layer"]
        WEB[Web UI]
        MOBILE[Android App]
        CLI[CLI / Scripts]
    end

    subgraph API["API Layer"]
        FASTAPI[FastAPI]
        V1["/api/v1"]
        AUTH[Auth Hooks]
        RATE[Rate Limiting]
        VALIDATE[Input Validation]
    end

    subgraph APP["Application Layer"]
        ENGINE[Pipeline Engine]
        QUEUE[Queue System]
        STATE[State Machine]
        EVENTS[Event Bus]
        ASSET[Asset Manager]
        PROMPT[Prompt Engine]
        MODELS[Model Manager]
    end

    subgraph PLUGIN["Plugin Layer"]
        REGISTRY[Provider Registry]
        LOADER[Plugin Loader]
        LLM[LLM Providers]
        IMG[Image Providers]
        VOICE[Voice Providers]
        SUB[Subtitle Providers]
        RENDER[Renderer Providers]
    end

    subgraph STORAGE["Storage Layer"]
        CACHE[(Cache)]
        OUTPUT[(Output)]
        TEMP[(Temp)]
        ASSETS[(Assets)]
    end

    Client -->|HTTP/REST| API
    API -->|Request| APP
    APP -->|Resolve Provider| PLUGIN
    PLUGIN -->|Read/Write| STORAGE
    APP -->|Read/Write| STORAGE

    classDef layer fill:#1a1a2e,stroke:#e94560,stroke-width:2px,color:#fff
    classDef component fill:#16213e,stroke:#0f3460,stroke-width:1px,color:#a8d8ea
    class Client,API,APP,PLUGIN,STORAGE layer
    class FASTAPI,V1,ENGINE,QUEUE,STATE,EVENTS,ASSET,PROMPT,MODELS,REGISTRY,LOADER component
```

---

## Layer Architecture

### 1. Client Layer

| Client | Purpose | Status |
|---|---|---|
| REST API | Primary interface for all clients | MVP |
| Android App | Future mobile controller | Future |
| CLI | Scripting and automation | Future |

All clients communicate exclusively through the REST API (ADR-007).

---

### 2. API Layer

```
FastAPI
  └── /api/v1/
        ├── health/          # Health & readiness
        ├── jobs/            # Job lifecycle
        ├── workflows/       # Workflow definitions
        ├── providers/       # Provider discovery
        ├── models/          # Model management
        └── generate/        # Single-entry generation
```

**Security** (MVP-ready):
- Input validation via Pydantic schemas
- File type whitelisting in all uploads
- Path traversal prevention
- Rate limiting hooks (pluggable, disabled by default)
- Safe temporary directories (randomized per job)

**API Versioning Strategy**:
- `/api/v1/` — Stable, backwards-compatible within v1
- `/api/v2/` — Future breaking changes
- Deprecation: v1 endpoints marked deprecated 2 releases before removal
- Content negotiation via `Accept` header for future flexibility
- No version in request body — version is URL-only

---

### 3. Application Layer

#### 3.1 Pipeline Engine

The heart of the system. A directed acyclic graph of independent nodes.

```mermaid
graph LR
    TOPIC[Topic] --> SCRIPT[ScriptNode]
    SCRIPT --> SCENE[SceneNode]
    SCENE --> PROMPT[PromptNode]
    PROMPT --> IMAGE[ImageNode]
    IMAGE --> VOICE[VoiceNode]
    VOICE --> SUB[SubtitleNode]
    SUB --> RENDER[RenderNode]
    RENDER --> EXPORT[ExportNode]

    classDef node fill:#0f3460,stroke:#e94560,stroke-width:2px,color:#fff
    class TOPIC,SCRIPT,SCENE,PROMPT,IMAGE,VOICE,SUB,RENDER,EXPORT node
```

**Each node implements**:

| Method | Purpose |
|---|---|
| `execute(context) -> NodeResult` | Run the node's logic |
| `rollback(context)` | Undo the node's effects on failure |
| `validate(context) -> bool` | Check prerequisites before execution |
| `status -> NodeStatus` | Current node state |

**Workflow JSON** — Pipelines are defined in JSON, not code:

```json
{
  "workflow": "shorts",
  "version": "1.0",
  "pipeline": ["script", "scene", "image", "voice", "subtitle", "render"],
  "config": {
    "script": { "model": "llama3", "language": "en", "style": "educational" },
    "image": { "model": "sdxl", "resolution": "1080x1920" },
    "voice": { "model": "piper", "voice": "en_US-amy-medium" },
    "subtitle": { "enabled": true, "style": "bottom-center" },
    "render": { "format": "mp4", "fps": 30 }
  }
}
```

Adding a new node (e.g., `lipsync`) requires only inserting it into the pipeline array — no code changes.

#### 3.2 Queue System

```
Client                    Queue                    Worker
  │                        │                        │
  │── POST /api/v1/jobs ──>│                        │
  │                        │── dequeue ────────────>│
  │                        │                        │── run pipeline
  │                        │                        │── update state
  │                        │<── result ─────────────│
  │<── 202 Job ID ────────│                        │
  │── GET /api/v1/jobs/id ──────────────────────────>│
  │<── Status + Progress ───────────────────────────│
```

Features:
- Multiple workers support (parallel rendering)
- Job cancellation (SIGTERM to current node, skip remaining)
- Job resumption (restart from failed node)
- Priority queuing (future)

#### 3.3 State Machine

Every job follows this state graph:

```mermaid
graph LR
    WAITING[WAITING] --> CREATED[CREATED]
    CREATED --> RUNNING[RUNNING]
    RUNNING --> COMPLETED[COMPLETED]
    RUNNING --> FAILED[FAILED]
    RUNNING --> RETRYING[RETRYING]
    RETRYING --> RUNNING
    FAILED --> RETRYING
    RUNNING --> CANCELLED[CANCELLED]
    WAITING --> CANCELLED
    CREATED --> CANCELLED

    classDef state fill:#16213e,stroke:#e94560,stroke-width:2px,color:#fff
    class WAITING,CREATED,RUNNING,COMPLETED,FAILED,RETRYING,CANCELLED state
```

| State | Meaning |
|---|---|
| `WAITING` | Queued, not yet picked up |
| `CREATED` | Job accepted, metadata saved |
| `RUNNING` | Pipeline actively executing |
| `COMPLETED` | All nodes executed successfully |
| `FAILED` | Unrecoverable error |
| `RETRYING` | Auto-retry in progress |
| `CANCELLED` | User-requested cancellation |

#### 3.4 Event Bus

Internal publish/subscribe system for loose coupling between modules.

**Core Events**:

| Event | Payload | Emitted By |
|---|---|---|
| `PipelineStarted` | job_id, workflow | Pipeline Engine |
| `NodeStarted` | job_id, node_name | Pipeline Engine |
| `NodeCompleted` | job_id, node_name, result | Pipeline Engine |
| `NodeFailed` | job_id, node_name, error | Pipeline Engine |
| `ScriptGenerated` | job_id, script | ScriptNode |
| `ScenesGenerated` | job_id, scenes | SceneNode |
| `PromptsGenerated` | job_id, prompts | PromptNode |
| `ImagesGenerated` | job_id, images | ImageNode |
| `VoiceGenerated` | job_id, clips | VoiceNode |
| `SubtitlesGenerated` | job_id, track | SubtitleNode |
| `RenderCompleted` | job_id, path | RenderNode |
| `ExportCompleted` | job_id, path | ExportNode |
| `PipelineCompleted` | job_id, result | Pipeline Engine |
| `PipelineFailed` | job_id, error | Pipeline Engine |
| `ModelDownloaded` | name, version | Model Manager |
| `ModelHealthChanged` | name, status | Model Manager |

Modules subscribe to events they care about. No direct method calls between unrelated modules.

#### 3.5 Asset Manager

Centralized filesystem access. No service touches the disk directly.

**Responsibilities**:
- Store and retrieve generated images
- Manage voice clips and audio files
- Serve font files and background music
- Handle temporary files with automatic cleanup
- Track file references by job ID
- Validate file types before storage

**Directory Layout**:

```
assets/
├── backgrounds/
├── fonts/
├── logos/
├── music/
└── avatar/

cache/
├── scripts/
├── images/
├── voice/
└── subtitles/

temp/
└── {job_id}/
    ├── images/
    ├── voice/
    ├── subtitles/
    └── render/

output/
└── {job_id}/
    └── final.mp4
```

- `cache/` — Reusable across jobs (keyed by content hash)
- `temp/` — Per-job working directory (auto-cleaned)
- `output/` — Final results (persistent)

#### 3.6 Prompt Engine

A template system that keeps prompts out of Python code.

**Features**:
- Jinja2 template rendering
- Variable injection from context
- Versioned templates (`prompts/v1/`, `prompts/v2/`)
- Multi-language support (`prompts/en/`, `prompts/hi/`)
- Style variants (`prompts/styles/educational/`, `prompts/styles/entertainment/`)

**Structure**:
```
prompts/
├── v1/
│   ├── script.j2
│   ├── scene.j2
│   └── image.j2
├── v2/  (future)
├── en/
│   └── ... (language-specific overrides)
├── hi/
│   └── ...
└── styles/
    ├── educational/
    │   └── image.j2
    └── entertaining/
        └── image.j2
```

#### 3.7 Model Manager

Manages the lifecycle of local AI models.

**Responsibilities**:
- Download models on demand
- Verify model integrity (checksums)
- Track model versions
- Store local paths
- Health check models (is Ollama running? Is model loaded?)
- Future: automatic updates, model switching

---

### 4. Plugin Layer (Providers)

#### 4.1 Provider Base

Every provider implements the `Provider` ABC:

| Method | Purpose |
|---|---|
| `initialize()` | Prepare the provider for use (load models, create clients) |
| `shutdown()` | Release provider resources (close connections, free memory) |
| `health()` | Return current `ProviderHealth` status |
| `metadata()` | Return `ProviderMetadata` (id, name, version, license, etc.) |
| `validate()` | Check provider preconditions before use (returns bool) |
| `name()` | Convenience: `self.metadata().provider_id` |
| `version()` | Convenience: `self.metadata().version` |
| `capabilities()` | Convenience: `self.metadata().capabilities` |

#### 4.2 Provider Health

```python
class HealthStatus(StrEnum):
    HEALTHY = "healthy"      # Fully operational
    DEGRADED = "degraded"    # Working but degraded (high latency, missing cache)
    UNHEALTHY = "unhealthy"  # Not available

@dataclass
class ProviderHealth:
    status: HealthStatus
    latency: float           # Response time in ms
    available: bool          # Accepting requests
    initialized: bool        # initialize() completed
    errors: list[str]        # Current errors
    warnings: list[str]      # Current warnings
    timestamp: datetime      # When check was performed
```

#### 4.3 Provider Capabilities

Providers declare which capability types they support:

| CapabilityType | Description |
|---|---|
| `TEXT_GENERATION` | Script/scene/prompt generation via LLM |
| `IMAGE_GENERATION` | Image generation from prompts |
| `VOICE_GENERATION` | Text-to-speech |
| `SUBTITLE_GENERATION` | Speech-to-text / subtitle generation |
| `RENDERING` | Video composition and encoding |

Each capability includes: models, languages, formats, resolutions, and flags for streaming/batch/offline support.

#### 4.4 Provider Registry

Services never instantiate providers directly. All providers are resolved through a central registry.

```
Service
  │
  │  "I need an ImageProvider for model 'sdxl'"
  │
  ▼
Provider Registry
  │
  │  resolve(IMAGE, "comfyui-sdxl") → class
  │  resolve_by_type(IMAGE) → [class, ...]
  │  resolve_by_capability(IMAGE_GENERATION) → [class, ...]
  │  health_report() → {"image": [{name, version, registered}, ...]}
  │
  ▼
ProviderFactory
  │
  │  Validates: class implements Provider
  │  Validates: metadata.provider_type matches requested type
  │  Validates: at least one capability declared
  │  Instantiates with config
  │
  ▼
Service receives provider instance (knows nothing about model details)
```

**Registry Methods**:

| Method | Purpose |
|---|---|
| `register()` | Register a provider class with metadata |
| `unregister()` | Remove a provider registration |
| `resolve(type, name?)` | Get provider class by type (and optional name) |
| `resolve_by_type(type)` | Get all provider classes of a type |
| `resolve_by_capability(cap)` | Get all providers supporting a capability |
| `exists(type, name)` | Check if a provider is registered |
| `list(type?)` | List registered metadata (optionally filtered by type) |
| `health_report()` | Aggregate overview of all registered providers |
| `clear()` | Remove all registrations |

#### 4.5 Provider Metadata

```python
@dataclass
class ProviderMetadata:
    provider_id: str                   # Unique identifier
    display_name: str                  # Human-readable name
    description: str                   # What this provider does
    author: str                        # Author/team name
    version: str                       # Semantic version
    provider_type: ProviderType        # LLM / IMAGE / VOICE / SUBTITLE / RENDERER
    license: str                       # License identifier (MIT, Apache-2.0, etc.)
    homepage: str                      # Project homepage URL
    documentation: str                 # Documentation URL
    tags: list[str]                    # Search/discovery tags
    dependencies: list[str]            # Runtime dependencies
    supported_platforms: list[str]     # "windows", "linux", "macos"
    capabilities: list[ProviderCapability]
```

#### 4.6 Plugin Architecture (Future)

Every AI provider is a plugin. Plugins are self-contained directories that can be added without modifying core code.

**Plugin Structure**:
```
plugins/
└── providers/
    ├── llm/
    │   ├── ollama/          # plugin
    │   │   ├── __init__.py
    │   │   ├── provider.py
    │   │   └── plugin.json  # metadata
    │   ├── openai/          # future plugin
    │   └── anthropic/       # future plugin
    ├── image/
    │   ├── comfyui/         # plugin
    │   └── diffusers/       # future plugin
    ├── voice/
    │   ├── piper/           # plugin
    │   └── kokoro/          # future plugin
    ├── subtitle/
    │   └── whisper/         # plugin
    └── renderer/
        └── ffmpeg/          # plugin
```

**Plugin Manifest** (`plugin.json`):
```json
{
  "name": "ollama",
  "version": "1.0.0",
  "type": "llm",
  "models": ["llama3", "mistral", "gemma"],
  "requires": ["ollama"],
  "config": {
    "base_url": {"default": "http://localhost:11434"},
    "timeout": {"default": 120}
  }
}
```

#### 4.7 Provider Interfaces

| Interface | Key Methods | Implementations |
|---|---|---|
| `LLMProvider` | `generate_script()`, `detect_scenes()`, `generate_prompt()` | Ollama |
| `ImageProvider` | `generate()` | ComfyUI, Diffusers |
| `VoiceProvider` | `generate()` | Piper, Kokoro |
| `SubtitleProvider` | `generate()` | Whisper |
| `RendererProvider` | `render()` | FFmpeg |

Every interface is an ABC extending `Provider`. Providers are loaded dynamically via the Plugin Loader.

---

### 5. Configuration Profiles

All configuration is environment-aware. Profiles define which settings apply.

| Profile | Use Case | Key Traits |
|---|---|---|
| `development` | Local development | Hot-reload, verbose logging, mock providers optional |
| `production` | Deployment | Optimized, minimal logging, error monitoring stubs |
| `testing` | CI/Automated tests | Mock providers, temp directories, deterministic |
| `offline` | Air-gapped / no internet | No model downloads, cache-only, local models |
| `cloud` | Future SaaS deployment | Remote storage, S3/GCS, Redis queue |

Selected via `APP_ENV` environment variable.

---

### 6. Dependency Graph

```
Module                     Depends On
──────────────────────     ─────────────────────────────
config/                    nothing (foundation)
core/logging               config/
core/exceptions            nothing
core/events                config/, logging/
core/state_machine         config/, events/
models/                    nothing (pure data)
schemas/                   models/

providers/base/            config/, models/
providers/llm/             providers/base/
providers/image/           providers/base/
providers/voice/           providers/base/
providers/subtitle/        providers/base/
providers/renderer/        providers/base/

plugins/plugin_loader/     config/, logging/, providers/base/
plugins/providers/*/       providers/*/, plugin.json

engine/registry/           config/, plugins/plugin_loader/
engine/pipeline/           models/, core/events/, core/state_machine/, 
                           engine/registry/, services/asset/, services/prompt/
engine/queue/              config/, core/events/, core/state_machine/, engine/pipeline/

services/asset/            config/, schemas/, core/events/
services/prompt/           config/, models/, schemas/
services/model_manager/    config/, core/events/

api/                       schemas/, engine/queue/, core/events/, 
                           services/model_manager/
security/                  config/, schemas/, models/
```

---

### 7. Data Flow (End-to-End)

```
1. Client sends: POST /api/v1/generate  { topic: "Quantum Physics" }
2. API validates request, creates Job (state=CREATED)
3. Job enters Queue (state=WAITING)
4. Worker picks up Job (state=RUNNING)
5. Pipeline Engine loads workflow from JSON
6. For each node in pipeline:
   a. Engine calls node.validate(context)
   b. Engine calls node.execute(context)
   c. Engine emits NodeCompleted event
   d. Asset Manager stores files
   e. Next node receives updated context
7. On all nodes complete:
   - State = COMPLETED
   - ExportNode produces final MP4
   - Event: PipelineCompleted
   - Temp files cleaned up
8. Client polls: GET /api/v1/jobs/{id}
   - Receives status + download URL
```

---

### 8. Database Decision

No database for MVP.

| Concern | MVP Solution | Future |
|---|---|---|
| Job metadata | JSON files per job | SQLite → PostgreSQL |
| Workflow configs | JSON files | Config DB |
| Model registry | JSON manifest | SQLite |
| Cache index | Content-hash lookup | Redis |
| User data | N/A (single-user) | PostgreSQL |

Rationale: Until the pipeline is stable, a database adds migration overhead without benefit. ADR-011.

---

### 9. Key Principles

- **Every provider is a plugin** — Drop-in directory, no core changes
- **No provider is special** — All implement the same base interface pattern
- **Services see interfaces, not implementations** — Resolved through Registry
- **No hardcoded prompts** — All prompts are Jinja2 templates in files
- **No direct filesystem access** — Always through Asset Manager
- **Loose coupling via events** — Modules emit, listen, never call directly
- **Workflow as config** — Pipeline defined in JSON, not in code
- **Async everywhere** — All I/O and AI calls are async
- **SOLID + DI** — Every class has one reason to change
