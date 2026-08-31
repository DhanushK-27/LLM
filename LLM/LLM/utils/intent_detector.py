def detect_intent(prompt: str):

    prompt = prompt.lower()

    if "summarize" in prompt:
        return "summarization"

    if "translate" in prompt:
        return "translation"

    if any(i in prompt for i in ["python", "java", "code"]):
        return "coding"

    if any(i in prompt for i in ["calculate", "solve"]):
        return "math"

    if any(i in prompt for i in ["explain", "what", "why"]):
        return "question_answering"

    return "general"