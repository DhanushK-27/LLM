import time
import ollama

from graph.state import AgentState
from config import (
    OLLAMA_MODEL,
    TEMPERATURE,
    TOP_P
)


class LLMAgent:

    def __init__(self):

        self.model = OLLAMA_MODEL


    def estimate_tokens(self, text):

        return int(len(text.split()) * 1.3)


    def generate(self, prompt):

        print("LLM START")

        start = time.perf_counter()

        response = ollama.chat(
            model=self.model,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            options={
                "temperature": TEMPERATURE,
                "top_p": TOP_P
            }
        )

        print("LLM END")

        latency = round(time.perf_counter() - start, 3)

        answer = response["message"]["content"]

        metadata = {
            "model": self.model,
            "latency": latency,
            "prompt_tokens": self.estimate_tokens(prompt),
            "response_tokens": self.estimate_tokens(answer),
            "total_tokens": self.estimate_tokens(prompt)
                            + self.estimate_tokens(answer)
        }

        return answer, metadata


    def run(self, state: AgentState):

        answer, metadata = self.generate(state["prompt"])

        state["response"] = answer

        state["llm_metadata"] = metadata

        state["status"] = "LLM_COMPLETED"

        return state