"""Research Brief. Запуск: ~/.local/bin/uv run streamlit run app.py"""
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

load_dotenv(Path(__file__).parent / ".env")  # ключи только на сервере

from agent import run  # noqa: E402
from clients import make_llm, make_search  # noqa: E402


def safe(text: str) -> str:
    """Текст из веба и от модели не превратится в ссылку или картинку."""
    return "".join("\\" + c if c in "\\`*_{}[]()<>#+-.!|~$:" else c for c in str(text))


st.set_page_config(page_title="Research Brief", page_icon="📝")
st.title("📝 Research Brief")
st.caption("Claude решает, что искать, Tavily ищет в интернете, до 3 поисков.")

topic = st.text_input("Тема", placeholder="Например: Claude Community × Tavily Build Day Miami")
if st.button("Собрать сводку", type="primary", disabled=not topic.strip()):
    with st.spinner("Агент ищет…"):
        try:
            result = run(topic, make_llm(), make_search())
        except Exception as e:
            st.error(f"Не получилось: {type(e).__name__}")
            st.stop()
    with st.expander("Шаги агента", expanded=True):
        for s in result["steps"]:
            st.write(safe(s))
    st.subheader("Сводка")
    st.write(safe(result["summary"]))
    for p in result["key_points"]:
        st.markdown(f"- {safe(p['point'])} — [источник]({p['url']})")
    st.caption(f"Токенов: {result['tokens']}")
