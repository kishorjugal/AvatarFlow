# Technology Stack

## Core Language

Python 3.12+

## Web Framework

FastAPI (async)

Pydantic v2 (validation, settings)

Uvicorn (ASGI server)

## Application Architecture

dependency-injector (DI container)

asyncio (async execution)

## Pipeline Engine

Custom DAG-based engine (no external workflow library)

Workflow definitions: JSON

## Templates

Jinja2 (prompt engine)

## File Processing

Pillow (image manipulation)

OpenCV (video frame processing)

MoviePy (optional, only if FFmpeg alone is insufficient)

## AI Models (Local)

Ollama (LLM — script, scene, prompt generation)

ComfyUI (image generation — SDXL, Flux)

Piper (text-to-speech)

Whisper (speech-to-text / forced alignment for subtitles)

Future: Kokoro, LivePortrait

## Media Processing

FFmpeg (rendering, compositing)

## Testing

Pytest

pytest-asyncio

pytest-mock

## Code Quality

Ruff (linter)

Black (formatter)

mypy (type checker — optional for MVP)

## Persistence (MVP)

JSON files (job metadata)

Content-hash filesystem cache

SQLite (post-MVP)

## Persistence (Future)

PostgreSQL

Redis (job queue + cache)

## Containerization

Docker

docker-compose (Ollama + ComfyUI + backend)

## CI/CD

GitHub Actions

## Versioning

Semantic versioning for plugins (plugin.json)

URL-based API versioning (/api/v1/, /api/v2/)
