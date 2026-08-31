import ollama

from graph.state import AgentState
from config import OLLAMA_MODEL


class SelfHealingAgent:

    def __init__(self):

        self.model = OLLAMA_MODEL

        self.max_retries = 3

        with open(
            "prompts/self_heal_prompt.txt",
            "r",
            encoding="utf-8"
        ) as f:

            self.system_prompt = f.read()

    def build_prompt(self, state: AgentState):

        return f"""
Original User Request

{state["user_input"]}

----------------------------------------

Generated Prompt

{state["prompt"]}

----------------------------------------

Previous Response

{state["response"]}

----------------------------------------

Evaluation Report

{state["evaluation"]}

----------------------------------------

Rewrite the prompt so that the next response is more accurate,
complete and better structured.

Return ONLY the improved prompt.
"""

    def improve_prompt(self, state: AgentState):

        print("========== SELF HEAL START ==========")

        prompt = self.build_prompt(state)

        response = ollama.chat(

            model=self.model,

            messages=[

                {
                    "role": "system",
                    "content": self.system_prompt
                },

                {
                    "role": "user",
                    "content": prompt
                }

            ],

            options={
                "temperature": 0.2
            }

        )

        print("========== SELF HEAL END ==========")

        return response["message"]["content"]

    def run(self, state: AgentState):

        if not state["needs_retry"]:

            state["status"] = "NO_RETRY_REQUIRED"

            return state

        if state["retry_count"] >= self.max_retries:

            state["needs_retry"] = False

            state["status"] = "MAX_RETRIES_REACHED"

            return state

        improved_prompt = self.improve_prompt(state)

        state["prompt"] = improved_prompt

        state["retry_count"] += 1

        state["status"] = "PROMPT_IMPROVED"

        return state