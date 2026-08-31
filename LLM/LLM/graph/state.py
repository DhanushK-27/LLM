from typing import TypedDict, Dict


class AgentState(TypedDict):

    user_input: str

    intent: str

    metadata: Dict

    prompt: str

    response: str

    evaluation: Dict

    llm_metadata: Dict

    retry_count: int

    status: str

    retry_count: int

    needs_retry: bool

    best_score: float

    best_response: str