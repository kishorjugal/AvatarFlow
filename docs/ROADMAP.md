# Roadmap

## Phase 0 — Foundation

Project setup

Configuration profiles (development | production | testing | offline)

Structured logging

Exception hierarchy + error handling

Expanded .env.example

FastAPI app factory with DI container

---

## Phase 1 — Core Infrastructure

Provider Registry + Plugin Loader

Plugin manifests (plugin.json)

Event Bus setup

State Machine

Asset Manager (local filesystem)

Model Manager (download, verify, health)

---

## Phase 2 — Prompt Engine

Jinja2 template system

Prompt versioning directory structure

Language variant support

Style variant support

---

## Phase 3 — API + Queue System

REST API (v1 routes)

Queue system (async job processing)

Job CRUD (create, status, cancel)

Health + readiness endpoints

---

## Phase 4 — Pipeline Engine

DAG-based pipeline engine

Node base class (execute, rollback, validate, status)

Workflow JSON loading

PipelineContext object

---

## Phase 5 — Script & Scene Generation

ScriptNode

SceneNode

LLM provider interface

Ollama plugin

---

## Phase 6 — Image Generation

PromptNode

ImageNode

Image provider interface

ComfyUI plugin

---

## Phase 7 — Voice Generation

VoiceNode

Voice provider interface

Piper plugin

---

## Phase 8 — Subtitle Generation

SubtitleNode

Subtitle provider interface

Whisper plugin

---

## Phase 9 — Rendering

RenderNode

ExportNode

Timeline builder

Renderer provider interface

FFmpeg plugin

---

## Phase 10 — Testing

Mock providers

Service unit tests

Node isolation tests

Pipeline end-to-end tests

API integration tests

---

## Phase 11 — Docker + CI/CD

Dockerfile (backend)

docker-compose.yml (backend + Ollama + ComfyUI)

GitHub Actions CI

---

## Future

Avatar support (LivePortrait)

Lip sync node

Auto upload (YouTube, Instagram, Facebook)

Android app (REST API client)

Cloud deployment profile (S3, Redis, PostgreSQL)
