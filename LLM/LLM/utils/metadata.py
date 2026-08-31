from datetime import datetime
import uuid

def estimate_complexity(prompt):

    count = len(prompt.split())

    if count < 20:
        return "Easy"

    if count < 80:
        return "Medium"

    return "Hard"


def estimate_tokens(prompt):

    return int(len(prompt.split()) * 1.3)


def create_metadata(prompt, intent):

    return {

        "timestamp": datetime.now().isoformat(),

        "intent": intent,

        "session_id": str(uuid.uuid4()),

        "complexity": estimate_complexity(prompt),

        "estimated_tokens": estimate_tokens(prompt)

    }