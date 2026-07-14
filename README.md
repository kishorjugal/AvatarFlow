# AvatarFlow

Open Source AI Video Factory

Generate professional faceless videos using local AI models.

## Pipeline

Topic → Script → Scene Detection → Prompt Generation → Image Generation → Voice Generation → Subtitle Generation → Rendering → Export

## Features

- Script AI (Ollama)
- Image AI (ComfyUI)
- Voice AI (Piper)
- Subtitle AI (Whisper)
- FFmpeg Rendering
- Plugin architecture (all providers are plugins)
- Workflow JSON (pipelines defined in config, not code)
- Queue system (async job processing)
- Asset Manager (centralized file management)
- Prompt Engine (Jinja2 templates with versioning)

## Future

- Avatar
- Lip Sync
- Mobile App
- Auto Upload
- Plugin marketplace

## Architecture

```
Client → REST API → Application Layer → Provider Registry → Plugins → Storage
```
