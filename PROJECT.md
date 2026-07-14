# AvatarFlow

AvatarFlow is an AI-powered faceless video generation platform.

## Goal

Generate YouTube Shorts automatically.

## Input

Topic

## Output

Professional MP4

## Pipeline

```
Topic
  ↓
ScriptNode (LLM)
  ↓
SceneNode (LLM)
  ↓
PromptNode (LLM / Prompt Engine)
  ↓
ImageNode (Image AI)
  ↓
VoiceNode (TTS)
  ↓
SubtitleNode (STT)
  ↓
RenderNode (FFmpeg)
  ↓
ExportNode
  ↓
Final MP4
```

## Architecture

```
Client → API → Application Layer → Provider Registry → Plugins → Storage
```

Application Layer components:

- Pipeline Engine (DAG of nodes)
- Queue System (async job processing)
- State Machine (job lifecycle)
- Event Bus (pub/sub)
- Asset Manager (filesystem abstraction)
- Prompt Engine (Jinja2 templates)
- Model Manager (model lifecycle)

## Current Version

MVP

## Future

- Avatar
- Lip Sync
- Auto Upload (YouTube, Instagram, Facebook)
- Android Controller
- Plugin System (provider marketplace)

## Principle

Everything must remain modular. Every provider is a plugin. Workflows are JSON, not code.
