blocked = [
    "malware",
    "virus",
    "hack",
    "phishing",
    "ransomware"
]


def check_safety(prompt):

    prompt = prompt.lower()

    for word in blocked:

        if word in prompt:
            return "unsafe"

    return "safe"