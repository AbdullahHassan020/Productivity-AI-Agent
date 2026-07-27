import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)


def ask_llm(messages):

    try:

        response = client.chat.completions.create(
            model="openai/gpt-oss-20b:free",
            messages=messages,
            temperature=0.2
        )

        return response.choices[0].message.content

    except Exception as e:

        return f"LLM ERROR: {str(e)}"