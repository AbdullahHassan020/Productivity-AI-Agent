from services.llm_service import ask_llm

from src.prompts import SYSTEM_PROMPT


def chatbot(state):

    messages = [

        {

            "role": "system",

            "content": SYSTEM_PROMPT

        }

    ]

    messages.extend(

        state["messages"]

    )

    answer = ask_llm(messages)

    return {

        "messages":

        state["messages"]

        +

        [

            {

                "role": "assistant",

                "content": answer

            }

        ]

    }