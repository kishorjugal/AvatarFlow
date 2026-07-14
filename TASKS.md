# MVP

## Phase 0 — Foundation ✅

- [x] pyproject.toml with dependencies
- [x] Configuration profiles (development | production | testing | offline)
- [x] Structured logging
- [x] Exception hierarchy + error handlers
- [x] FastAPI app factory + DI container
- [x] Health endpoint
- [x] Tests for everything (64 passing)

## Phase 1 — Provider Foundation ✅

- [x] Provider ABC (name, version, metadata, capabilities, initialize, shutdown, health)
- [x] ProviderType enum
- [x] Metadata dataclasses (ProviderMetadata, ProviderCapability, ProviderHealth)
- [x] Provider exceptions (7 classes)
- [x] ProviderRegistry (register, unregister, resolve, list, exists, clear)
- [x] ProviderFactory (create by type + name, uses registry only)
- [x] Type-specific interfaces (LLM, Image, Voice, Subtitle, Renderer)
- [x] FakeProvider implementations for all 5 types
- [x] 180 tests passing (64 Sprint 0 + 116 new Sprint 1)

## Phase 1.5 — Provider Foundation Refinement ✅

- [x] Architectural review — fixed circular import, redundant registry check, unused imports
- [x] CapabilityType enum (text_generation, image_generation, voice_generation, subtitle_generation, rendering)
- [x] HealthStatus enum (healthy, degraded, unhealthy)
- [x] ProviderHealth model with status, latency, available, initialized, errors, warnings, timestamp
- [x] ProviderCapability model with capability_type, models, languages, formats, resolutions, streaming/batch/offline flags
- [x] ProviderMetadata model with provider_id, display_name, author, version, license, homepage, documentation, tags, dependencies, supported_platforms
- [x] Provider validate() lifecycle method
- [x] Registry: resolve_by_type(), resolve_by_capability(), health_report()
- [x] Factory: validates class implements Provider, metadata type matches, capabilities non-empty
- [x] 100% code coverage on all provider modules (217 statements, 0 missed)
- [x] 213 tests passing (64 Sprint 0 + 149 Sprint 1/1.5)

## Phase 2 — Core Infrastructure

- [ ] Plugin Loader + plugin.json manifests
- [ ] Event Bus
- [ ] State Machine (WAITING → COMPLETED / FAILED / CANCELLED)
- [ ] Asset Manager
- [ ] Model Manager

## Phase 3 — Prompt Engine

- [ ] Jinja2 template loading
- [ ] Prompt versioning
- [ ] Language variants
- [ ] Style variants

## Phase 4 — API + Queue

- [ ] Queue system
- [ ] /api/v1/jobs (create, status, list, cancel)
- [ ] /api/v1/generate
- [ ] /api/v1/providers
- [ ] /api/v1/models
- [ ] /api/v1/workflows

## Phase 5 — Pipeline Engine

- [ ] Node base class
- [ ] DAG execution engine
- [ ] Workflow JSON parser
- [ ] PipelineContext

## Phase 6 — Script & Scene

- [x] LLMProvider interface
- [ ] Ollama plugin
- [ ] ScriptNode
- [ ] SceneNode

## Phase 7 — Image Generation

- [x] ImageProvider interface
- [ ] ComfyUI plugin
- [ ] PromptNode
- [ ] ImageNode

## Phase 8 — Voice Generation

- [x] VoiceProvider interface
- [ ] Piper plugin
- [ ] VoiceNode

## Phase 9 — Subtitles

- [x] SubtitleProvider interface
- [ ] Whisper plugin
- [ ] SubtitleNode

## Phase 10 — Rendering

- [x] RendererProvider interface
- [ ] FFmpeg plugin
- [ ] Timeline builder
- [ ] RenderNode
- [ ] ExportNode

## Phase 11 — Testing

- [ ] Mock providers
- [ ] Service unit tests
- [ ] Node isolation tests
- [ ] Pipeline end-to-end tests
- [ ] API integration tests

## Phase 12 — Docker + CI

- [ ] Dockerfile
- [ ] docker-compose.yml
- [ ] GitHub Actions CI

## Future

- [ ] Avatar processing (LivePortrait)
- [ ] Lip sync node
- [ ] YouTube upload
- [ ] Instagram upload
- [ ] Facebook upload
- [ ] Android app
- [ ] Cloud profile (S3, Redis, PostgreSQL)
- [ ] Multi-user support
