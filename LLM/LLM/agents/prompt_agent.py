import json
from pathlib import Path

from graph.state import AgentState


class PromptAgent:

    def __init__(self):

        self.prompt_dir = Path("prompts")

        self.system_prompt = self.load_text("system.txt")
        self.constraints = self.load_text("constraints.txt")
        self.roles = self.load_json("roles.json")
        self.tasks = self.load_json("tasks.json")
        self.examples = self.load_json("examples.json")

    def load_text(self, filename):

        file_path = self.prompt_dir / filename

        if file_path.exists():
            return file_path.read_text(encoding="utf-8")

        return ""

    def load_json(self, filename):

        file_path = self.prompt_dir / filename

        if file_path.exists():
            with open(file_path, "r", encoding="utf-8") as f:
                return json.load(f)

        return {}

    def build_prompt(self, state: AgentState):

        intent = state.get("intent", "general")

        role = self.roles.get(intent, self.roles.get("default", ""))

        task = self.tasks.get(intent, self.tasks.get("default", ""))

        example = self.examples.get(intent, "")

        prompt = f"""
{self.system_prompt}

-----------------------------
ROLE
-----------------------------
{role}

-----------------------------
TASK
-----------------------------
{task}

-----------------------------
CONSTRAINTS
-----------------------------
{self.constraints}

-----------------------------
EXAMPLE
-----------------------------
{example}

-----------------------------
USER QUERY
-----------------------------
{state["user_input"]}
"""

        return prompt.strip()

    def run(self, state: AgentState):

        prompt = self.build_prompt(state)

        state["prompt"] = prompt

        state["status"] = "Prompt Generated"

        return state