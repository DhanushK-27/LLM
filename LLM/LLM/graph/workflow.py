from langgraph.graph import StateGraph, END

from graph.state import AgentState

# Agents
from agents.input_agent import input_agent
from agents.prompt_agent import PromptAgent
from agents.llm_agent import LLMAgent
from agents.evaluator_agent import EvaluatorAgent
from agents.self_healing_agent import SelfHealingAgent
from agents.memory_agent import MemoryAgent


# --------------------------------------------------
# Initialize agents
# --------------------------------------------------

prompt_agent = PromptAgent()
llm_agent = LLMAgent()
evaluator_agent = EvaluatorAgent()
self_healing_agent = SelfHealingAgent()
memory_agent = MemoryAgent()


# --------------------------------------------------
# Routing Logic
# --------------------------------------------------

def route_after_evaluation(state: AgentState):
    """
    Decide whether to retry or finish.
    """

    if state["needs_retry"] and state["retry_count"] < 3:
        return "heal"

    return "memory"


# --------------------------------------------------
# Create Graph
# --------------------------------------------------

workflow = StateGraph(AgentState)


# --------------------------------------------------
# Register Nodes
# --------------------------------------------------

workflow.add_node("input", input_agent)

workflow.add_node("prompt", prompt_agent.run)

workflow.add_node("llm", llm_agent.run)

workflow.add_node("evaluate", evaluator_agent.run)

workflow.add_node("heal", self_healing_agent.run)

workflow.add_node("memory", memory_agent.run)


# --------------------------------------------------
# Entry Point
# --------------------------------------------------

workflow.set_entry_point("input")


# --------------------------------------------------
# Normal Flow
# --------------------------------------------------

workflow.add_edge("input", "prompt")

workflow.add_edge("prompt", "llm")

workflow.add_edge("llm", "evaluate")


# --------------------------------------------------
# Conditional Routing
# --------------------------------------------------

workflow.add_conditional_edges(

    "evaluate",

    route_after_evaluation,

    {

        "heal": "heal",

        "memory": "memory"

    }

)


# --------------------------------------------------
# Retry Loop
# --------------------------------------------------

workflow.add_edge("heal", "llm")


# --------------------------------------------------
# Finish
# --------------------------------------------------

workflow.add_edge("memory", END)


# --------------------------------------------------
# Compile Graph
# --------------------------------------------------

graph = workflow.compile()