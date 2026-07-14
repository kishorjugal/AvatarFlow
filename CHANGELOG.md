# Changelog

## [1.1.0] — Sprint 1.5 — Provider Foundation Refinement

### Added
- CapabilityType enum (TEXT_GENERATION, IMAGE_GENERATION, VOICE_GENERATION, SUBTITLE_GENERATION, RENDERING)
- HealthStatus enum (HEALTHY, DEGRADED, UNHEALTHY)
- Expanded ProviderHealth: status, latency, available, initialized, errors, warnings, timestamp
- Expanded ProviderCapability: capability_type, models, languages, formats, resolutions, streaming/batch/offline flags
- Expanded ProviderMetadata: provider_id, display_name, author, license, homepage, documentation, tags, dependencies, supported_platforms
- Provider.validate() abstract method for precondition checking
- Registry.resolve_by_type() — get all providers of a type
- Registry.resolve_by_capability() — get all providers supporting a capability
- Registry.health_report() — aggregate provider overview
- Factory validation: rejects non-Provider classes, type mismatches, missing capabilities
- 100% code coverage on all provider modules (217 statements)

### Changed
- Provider.name() now returns metadata.provider_id instead of metadata.name
- ProviderHealth.healthy → ProviderHealth.status (HealthStatus enum)
- ProviderCapability.name → ProviderCapability.capability_type (CapabilityType enum)
- ProviderMetadata.name → ProviderMetadata.provider_id
- Removed ProviderMetadata.website → now ProviderMetadata.homepage
- Removed ProviderMetadata.config_schema → now per-capability parameters
- FakeProviders updated for new model shapes
- All test suites updated for model changes

### Fixed
- Removed dead code in ProviderFactory (redundant exists() check after resolve())
- Cleaned up unused imports (Provider, ProviderHealth)

## [1.0.0] — Sprint 1 — Provider Foundation

### Added
- Provider ABC (initialize, shutdown, health, metadata, name, version, capabilities)
- ProviderType enum (LLM, IMAGE, VOICE, SUBTITLE, RENDERER)
- ProviderMetadata, ProviderCapability, ProviderHealth dataclasses
- 7 provider exceptions (ProviderNotFoundError, ProviderAlreadyRegisteredError, etc.)
- ProviderRegistry (register, unregister, resolve, list, exists, clear)
- ProviderFactory (create by type + name, uses registry only)
- Type-specific interfaces (LLMProvider, ImageProvider, VoiceProvider, SubtitleProvider, RendererProvider)
- FakeProvider implementations for all 5 types
- 116 provider tests (180 total with Sprint 0)

## [0.1.0] — Sprint 0 — Foundation

### Added
- Project scaffolding (pyproject.toml, configuration profiles)
- Structured logging
- Exception hierarchy (AvatarFlowError → ProviderError, PipelineError, etc.)
- FastAPI app factory with DI container
- Health endpoint
- 64 foundation tests
