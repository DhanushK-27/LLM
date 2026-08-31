import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import sqlite3
import pandas as pd
import streamlit as st

from graph.workflow import graph
from database.database import initialize_database
from database.schema import create_tables

DATABASE = "database/llmops.db"

initialize_database()
create_tables()

st.set_page_config(
    page_title="LLMOps Dashboard",
    layout="wide"
)

st.title("🤖 Autonomous LLM Reliability & Self-Healing Platform")

# Sidebar
st.sidebar.header("Run Prompt")

user_input = st.sidebar.text_area(
    "Enter Prompt",
    height=150
)

if st.sidebar.button("Run"):

    state = {
        "user_input": user_input,
        "intent": "",
        "safety": "",
        "metadata": {},
        "prompt": "",
        "response": "",
        "evaluation": {},
        "llm_metadata": {},
        "retry_count": 0,
        "needs_retry": False,
        "status": ""
    }

    result = graph.invoke(state)

    st.subheader("Response")
    st.write(result["response"])

    st.subheader("Evaluation")
    st.json(result["evaluation"])

    st.subheader("LLM Metadata")
    st.json(result["llm_metadata"])

# History
st.header("Execution History")

conn = sqlite3.connect(DATABASE)

df = pd.read_sql_query(
    "SELECT * FROM executions ORDER BY id DESC",
    conn
)

conn.close()

if not df.empty:
    st.dataframe(df)
else:
    st.info("No executions yet.")