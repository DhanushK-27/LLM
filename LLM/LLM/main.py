from agents.input_agent import input_agent

state = {
    "user_input": "Explain LangGraph",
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

result = input_agent(state)

print(result)