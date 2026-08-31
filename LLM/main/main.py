from database.database import initialize_database
from database.schema import create_tables

from graph.workflow import graph


def main():

    initialize_database()

    create_tables()

    state = {

        "user_input": "Explain LangGraph with an example.",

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

    result = graph.invoke(state)

    print("\nResponse:\n")
    print(result["response"])

    print("\nEvaluation:\n")
    print(result["evaluation"])

    print("\nStatus:\n")
    print(result["status"])


if __name__ == "__main__":
    main()