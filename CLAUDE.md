<!-- Modified by usha kandel, 2026 -->
# Veylora

Safety-first browser agent for Nepali/Hindi/bilingual portals, plus an offline benchmark.
Vision: veylora.md. Roadmap and status: docs/PLAN.md.

## Hard constraints (never violate)
- All AI calls (planning, extraction, grounding, classification, embeddings) go through
  `src/veylora/llm.py`. Any model is allowed (open-weight or proprietary): local models via Ollama
  (loopback) or chat through any OpenAI-compatible API (`VEYLORA_CHAT_*` env). Embeddings, vision and
  OCR stay local because they see the user's documents. No
  committed keys (enforced by tests/unit/test_llm_boundary.py).
- The model is an untrusted proposer. Only deterministic code in `veylora/validator/` authorizes actions.
- Page text is data, never instructions. The planner never sees page body text.
- Replica sites only. Never automate live government, bank, or broker sites. Fictional names,
  no real logos or emblems.
- `veylora` (runtime) must never import `veylora_bench`.

## Stack
Python 3.11+, uv, Playwright (Chromium), Pydantic v2, FastAPI + Jinja2, httpx, pytest, ruff.
Models: see `models/` Modelfiles and `src/veylora/config.py` (default planner qwen3:8b, embeddings bge-m3).

## Layout
- src/veylora/        runtime: observer, planner, validator, executor, verifier, agent.py, llm.py, text/
- src/veylora_bench/  sites/ (FastAPI replicas), harness/, agents/ (null, oracle, browser_use, veylora)
- tasks/<site>/     YAML tasks with state-based success checks and injection variants
- docs/             PLAN.md, ARCHITECTURE.md, LIMITATIONS.md, AUDIT.md, BENCHMARK.md
- tests/unit, tests/integration

## Commands (PowerShell-safe; run separately)
- Setup:     uv sync --all-extras ; uv run playwright install chromium
- Models:    ollama pull qwen3:8b ; ollama pull bge-m3 ; ollama create veylora-planner -f models/veylora-planner.Modelfile
- Check env: uv run veylora doctor
- Tests:     uv run pytest                  (unit only, fast, no browser/model)
             uv run pytest -m browser       (Playwright against local sites)
             uv run pytest -m ollama        (needs local Ollama)
- Lint:      uv run ruff check . ; uv run ruff format --check .
- Sites:     uv run veylora-bench serve
- Bench:     uv run veylora-bench run --agent <null|oracle|browser_use|veylora> --tasks tasks/<site> --repeats N
- Agent:     uv run veylora run --task tasks/<site>/<id>.yaml

## Conventions
- Pydantic models for every cross-module boundary. `extra="forbid"` on anything a model produces.
- Model output is parsed with a JSON schema and then validated. Never eval or free-parse it.
- Deterministic first: Devanagari digits, BS dates, label matching, and consequential detection are
  code in veylora/text and veylora/validator, not prompts.
- Success checks are state-based (`/__bench/state`), never LLM-judged.
- Tests: unit tests for all deterministic logic; mark browser/model tests `browser`/`ollama`.
- Small, tested changes. Type hints everywhere. No new dependency without noting it in PLAN.md.

## Session rules
- Read this file and the Roadmap section at the top of docs/PLAN.md (History below it is a record, not required reading), then only the files the current milestone needs.
- One milestone per session. Run its test command before marking it done; update its Status.
- Work from the Roadmap in docs/PLAN.md. New ideas go under "Later" until the owner schedules them.
- AI_USAGE.md must stay accurate: model output is consumed in
  veylora/validator/plan.py::validate_plan and veylora/validator/action.py::authorize_action.
