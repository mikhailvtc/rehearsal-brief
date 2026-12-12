# Research Brief

Type a topic — Claude decides what to search, calls Tavily as a tool (up to 3 searches) and returns a short brief where every point links to a real source.

## Run

```bash
pip install -r requirements.txt   # or: uv pip install -r requirements.txt
cp .env.example .env              # fill ANTHROPIC_API_KEY and TAVILY_API_KEY
streamlit run app.py
```

Tests (no network): `pytest -q`

## How it works

```
topic ─▶ Claude (tools: web_search, submit_brief)
            │ web_search ─▶ Tavily ─▶ results wrapped as untrusted data
            ▼ up to 3 searches, then only submit_brief is offered
        summary + key points with sources
```

- `agent.py` — agent loop, search cap, keeps only URLs that really came from Tavily.
- `clients.py` — Claude (Haiku by default, `CLAUDE_MODEL` to change) and Tavily clients.
- `app.py` — Streamlit UI with the agent's steps.

## Built with
Claude (Anthropic API) · Tavily Search
