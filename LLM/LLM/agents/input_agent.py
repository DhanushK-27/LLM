from graph.state import AgentState

from utils.validator import validate_input
from utils.intent_detector import detect_intent
from utils.safety_checker import check_safety
from utils.metadata import create_metadata

from database.database import save_prompt


def input_agent(state: AgentState):

    prompt = validate_input(state["user_input"])

    intent = detect_intent(prompt)

    safety = check_safety(prompt)

    metadata = create_metadata(prompt, intent)

    save_prompt(
        prompt=prompt,
        intent=intent,
        complexity=metadata["complexity"],
        safety=safety,
        timestamp=metadata["timestamp"],
        status="received"
    )

    state["intent"] = intent
    state["safety"] = safety
    state["metadata"] = metadata
    state["status"] = "validated"

    
    return state