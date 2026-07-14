# Pipeline

## Architecture

The pipeline is a directed acyclic graph (DAG) of independent nodes. Nodes are defined in a Workflow JSON file and executed by the Pipeline Engine.

## Pipeline Graph

```mermaid
graph TB
    T[Topic] --> SN[ScriptNode]
    SN --> SC[SceneNode]
    SC --> PN[PromptNode]
    PN --> IN[ImageNode]
    IN --> VN[VoiceNode]
    VN --> ST[SubtitleNode]
    ST --> RN[RenderNode]
    RN --> EN[ExportNode]
    EN --> V((Final MP4))

    style T fill:#1a1a2e,stroke:#e94560,color:#fff
    style V fill:#1a1a2e,stroke:#e94560,color:#fff
```

## Node Interface

Every node implements exactly four methods:

```
execute(context: PipelineContext) -> NodeResult
rollback(context: PipelineContext) -> None
validate(context: PipelineContext) -> bool
status -> NodeStatus
```

| Method | Called When | Purpose |
|---|---|---|
| `validate` | Before `execute` | Check preconditions (model loaded, disk space, etc.) |
| `execute` | Node is active | Run the node's logic |
| `rollback` | Node fails | Undo side effects, clean up temp files |
| `status` | Any time | Report current state (PENDING, RUNNING, DONE, FAILED) |

## Node Descriptions

| Node | Input | Output | Provider Used |
|---|---|---|---|
| **ScriptNode** | Topic string | Script object (title + paragraphs) | LLMProvider |
| **SceneNode** | Script | List[Scene] (scenes with timestamps) | LLMProvider |
| **PromptNode** | Scenes | List[Prompt] (image prompts per scene) | LLMProvider or PromptEngine |
| **ImageNode** | Prompts | List[Image] (generated images) | ImageProvider |
| **VoiceNode** | Script | List[AudioClip] (voiceover clips) | VoiceProvider |
| **SubtitleNode** | Audio + Script | SubtitleTrack (SRT/VTT) | SubtitleProvider |
| **RenderNode** | Images + Audio + Subtitles | Raw video file | RendererProvider |
| **ExportNode** | Raw video + metadata | Final MP4 with metadata | FFmpeg |

## Workflow JSON

Pipelines are defined as JSON files, not Python code.

```json
{
  "workflow": "shorts",
  "version": "1.0",
  "pipeline": [
    "script",
    "scene",
    "image",
    "voice",
    "subtitle",
    "render"
  ],
  "config": {
    "script": {
      "model": "llama3",
      "language": "en",
      "style": "educational"
    },
    "scene": {
      "min_scenes": 5,
      "max_scenes": 10
    },
    "image": {
      "model": "sdxl",
      "resolution": "1080x1920",
      "style": "cinematic"
    },
    "voice": {
      "model": "piper",
      "voice": "en_US-amy-medium",
      "rate": 1.0
    },
    "subtitle": {
      "enabled": true,
      "style": "bottom-center",
      "font": "Arial"
    },
    "render": {
      "format": "mp4",
      "fps": 30,
      "resolution": "1080x1920"
    }
  }
}
```

## Adding a New Node

To add a lip-sync node in the future:

1. Create `nodes/lipsync.py` with `execute()`, `rollback()`, `validate()`, `status`
2. Register it in the Workflow JSON:
```json
"pipeline": ["script", "scene", "image", "voice", "lipsync", "subtitle", "render"]
```

No core code changes required.

## Context Object

The `PipelineContext` flows through all nodes. Each node reads what it needs and writes what it produces.

```
PipelineContext:
  job_id: str
  workflow: WorkflowConfig
  topic: str
  script: Script | None
  scenes: list[Scene] | None
  prompts: list[Prompt] | None
  images: list[ImageAsset] | None
  audio_clips: list[AudioAsset] | None
  subtitle_track: SubtitleTrack | None
  raw_video: FileRef | None
  final_video: FileRef | None
  errors: list[NodeError]
  metadata: dict
```

## Error Handling

- If `validate()` returns `False`, node is skipped (or pipeline fails, configurable)
- If `execute()` raises, `rollback()` is called
- Pipeline Engine decides: retry, fail, or skip node
- Failed nodes emit `NodeFailed` event
- Rolled-back nodes clean up temp assets via Asset Manager
