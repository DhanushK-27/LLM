MAX_PROMPT_LENGTH = 5000


def validate_input(prompt: str):

    if prompt is None:
        raise ValueError("Prompt is None")

    prompt = prompt.strip()

    if len(prompt) == 0:
        raise ValueError("Prompt is empty")

    if len(prompt) > MAX_PROMPT_LENGTH:
        raise ValueError("Prompt exceeds limit")

    return prompt