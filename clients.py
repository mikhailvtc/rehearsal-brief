"""Настоящие Claude и Tavily. Ключи только из .env на сервере."""
import os

import anthropic
from tavily import TavilyClient

MODEL = os.getenv("CLAUDE_MODEL", "claude-haiku-5-5")


def make_llm():
    client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"], timeout=30, max_retries=1)

    def llm(system, messages, tools):
        r = client.messages.create(
            model=MODEL, max_tokens=1500, system=system, messages=messages, tools=tools,
            tool_choice={"type": "auto", "disable_parallel_tool_use": True},
        )
        blocks = []
        for b in r.content:
            if b.type == "text":
                blocks.append({"type": "text", "text": b.text})
            elif b.type == "tool_use":
                blocks.append({"type": "tool_use", "id": b.id, "name": b.name, "input": b.input})
        return {"blocks": blocks, "tokens": r.usage.input_tokens + r.usage.output_tokens}

    return llm


def make_search():
    client = TavilyClient(api_key=os.environ["TAVILY_API_KEY"])

    def search(query):
        resp = client.search(query, search_depth="basic", max_results=4, timeout=20)
        return [
            {"title": r.get("title") or "", "url": r["url"], "content": r.get("content") or ""}
            for r in resp.get("results", []) if r.get("url")
        ]

    return search
