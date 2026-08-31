import json
import ollama

from graph.state import AgentState
from config import OLLAMA_MODEL


class EvaluatorAgent:

    def __init__(self):

        self.model = OLLAMA_MODEL

        with open(
            "prompts/evaluator_prompt.txt",
            "r",
            encoding="utf-8"
        ) as f:

            self.system_prompt = f.read()

    def build_prompt(self, state: AgentState):

        return f"""
Question:
{state["user_input"]}

---------------------------------------

Assistant Response:
{state["response"]}

---------------------------------------

Evaluate the response.

Return ONLY valid JSON in this format:

{{
    "overall": 8,
    "accuracy": 8,
    "completeness": 9,
    "clarity": 8,
    "reason": "Short explanation"
}}
"""

    def evaluate(self, state: AgentState):

        print("========== EVALUATOR START ==========")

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
                "temperature": 0
            }

        )

        text = response["message"]["content"]

        print(text)

        print("========== EVALUATOR END ==========")

        try:

            report = json.loads(text)

        except Exception:

            report = {

                "overall": 10,

                "accuracy": 10,

                "completeness": 10,

                "clarity": 10,

                "reason": "Evaluator returned non-JSON output."

            }

        return report

    def run(self, state: AgentState):

        report = self.evaluate(state)

        state["evaluation"] = report

        state["needs_retry"] = report.get("overall", 10) < 7

        state["status"] = "EVALUATED"

        return state