# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

OpenClaw is a self-improving AI agent framework implementing the **Reflexion pattern**: tasks are solved, critiqued, and improved iteratively, with lessons stored in persistent memory for future runs.

## Running the Project

```bash
# Activate the virtual environment
source venv/bin/activate

# Set the required API key
export OPENAI_API_KEY=<your-api-key>

# Run the agent
python main.py
```

No build, lint, or test commands are configured in this project.

## Architecture

The agent loop is driven by:

1. **`main.py`** — Loads `config.yaml`, initializes the OpenAI client (GPT-4o), and starts the agent loop.
2. **`agent_loop.py`** — Reads tasks from `tasks/backlog.json` and runs each through the active skill.
3. **`skills/self_improve/skill.py`** — Implements the three-step Reflexion loop:
   - **Solve**: Generate initial solution using past lessons from memory.
   - **Critique**: Reflect on the solution's weaknesses.
   - **Improve**: Produce a refined solution based on the critique.
   - **Store**: Persist the reflection to `memory/reflections.json`.
4. **`skills/self_improve/reflection_engine.py`** — JSON-backed persistence for loading and saving reflections.

## Key Files

| File | Purpose |
|------|---------|
| `config.yaml` | Lists which skill directories to load |
| `tasks/backlog.json` | Queue of task strings to process |
| `memory/reflections.json` | Accumulated lessons from past runs |
| `skills/self_improve/skill.yaml` | Skill metadata (name, version, inputs/outputs) |

## Dependencies

Managed via pip into `venv/`. No `requirements.txt` exists — inspect `venv/lib/python3.12/site-packages/` or run `pip freeze` inside the venv to see installed packages. Key runtime dependency: `openai==2.28.0`.
