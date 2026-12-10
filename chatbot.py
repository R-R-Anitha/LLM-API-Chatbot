
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key is missing!")

client = genai.Client(api_key=api_key)


def get_response(question, chat_history):

    conversation = ""

    for message in chat_history:
        role = message["role"]
        content = message["content"]

        conversation += f"\n{role}: {content}"

    prompt = f"""
    You are a helpful general-purpose AI assistant.
    Answer the user's questions clearly.

    Previous conversation:
    {conversation}

    user: {question}
    assistant:
    """

    response = client.interactions.create(
        model="gemini-3.8-flash",
        input=prompt
    )

    return response.output_text
