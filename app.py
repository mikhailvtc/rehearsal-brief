"""Запуск: ~/.local/bin/uv run streamlit run app.py"""
import os
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

load_dotenv(Path(__file__).parent / ".env")  # ключи только на сервере

st.set_page_config(page_title="Build Day", page_icon="⚡")
st.title("⚡ Build Day")
for key in ("ANTHROPIC_API_KEY", "TAVILY_API_KEY"):
    st.write(("✅" if os.getenv(key) else "❌"), key)
