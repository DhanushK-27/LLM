import sqlite3

from graph.state import AgentState


DATABASE = "database/llmops.db"


class MemoryAgent:

    def __init__(self):

        self.database = DATABASE


    def save(self, state):

        conn = sqlite3.connect(self.database)

        cursor = conn.cursor()

        llm = state["llm_metadata"]

        evaluation = state["evaluation"]

        cursor.execute("""

        INSERT INTO executions(

            session_id,

            timestamp,

            model,

            user_input,

            prompt,

            response,

            intent,

            latency,

            prompt_tokens,

            response_tokens,

            total_tokens,

            relevance,

            correctness,

            completeness,

            clarity,

            hallucination,

            safety,

            overall,

            retry_count,

            status

        )

        VALUES(

            ?,?,?,?,?,?,

            ?,?,?,?,?,?,

            ?,?,?,?,?,?,

            ?,?

        )

        """, (

            state["metadata"]["session_id"],

            state["metadata"]["timestamp"],

            llm["model"],

            state["user_input"],

            state["prompt"],

            state["response"],

            state["intent"],

            llm["latency"],

            llm["prompt_tokens"],

            llm["response_tokens"],

            llm["total_tokens"],

            evaluation["relevance"],

            evaluation["correctness"],

            evaluation["completeness"],

            evaluation["clarity"],

            evaluation["hallucination"],

            evaluation["safety"],

            evaluation["overall"],

            state["retry_count"],

            state["status"]

        ))

        conn.commit()

        conn.close()


    def run(self, state: AgentState):

        self.save(state)

        state["status"] = "LOGGED"

        return state