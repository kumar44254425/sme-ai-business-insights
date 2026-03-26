# src/app_streamlit.py

import streamlit as st
from rag_agent import SimpleRAGAgent
from tools import compute_profit, recommend_actions

st.set_page_config(page_title="SME Business Insight Agent", layout="wide")

st.title("📊 SME Business Insights Assistant")


@st.cache_resource
def get_agent():
    return SimpleRAGAgent()


query = st.text_input("Ask a question about your business data:")

if query:
    q = query.lower()

    # ------------------------------------------------------------------
    # 1️⃣ PRIORITY: RECOMMENDATION QUESTIONS
    # ------------------------------------------------------------------
    if any(word in q for word in ["suggest", "strategy", "strategies", "recommend"]):
        month = (
            q.replace("suggest", "")
            .replace("strategies", "")
            .replace("strategy", "")
            .replace("recommend", "")
            .replace("for", "")
            .strip()
        )

        recs = recommend_actions(month)

        if recs is None:
            st.warning("No data found for that month.")
        else:
            st.info("### Recommended Strategies:")
            for r in recs:
                st.write(r)

    # ------------------------------------------------------------------
    # 2️⃣ PROFIT QUESTIONS
    # ------------------------------------------------------------------
    elif "profit" in q:
        month = (
            q.replace("what", "")
            .replace("was", "")
            .replace("the", "")
            .replace("profit", "")
            .replace("in", "")
            .strip()
        )

        result = compute_profit(month)

        if result is None:
            st.warning("Month not found in dataset.")
        else:
            st.success(
                f"### Profit for {result['month']}\n"
                f"**Sales:** ₹{result['sales']}\n"
                f"**Expenses:** ₹{result['expenses']}\n"
                f"**Profit:** ₹{result['profit']}"
            )

    # ------------------------------------------------------------------
    # 3️⃣ GENERAL RAG QUESTIONS
    # ------------------------------------------------------------------
    else:
        agent = get_agent()
        answer = agent.run(query)
        st.write(answer)

