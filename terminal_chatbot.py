
import os
from dotenv import load_dotenv
from google import genai

# Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key is missing!")

# Create Gemini client
client = genai.Client(api_key=api_key)

# Chatbot heading
print("=" * 40)
print("         PYTHON AI CHATBOT")
print("=" * 40)

# Get user's name
name = input("\nEnter your name: ")

print(f"\nWelcome {name}!")
print("Ask me anything. Type 'exit' to quit.")

# Chat loop
while True:

    question = input(f"\n{name}: ")

    if question.lower() == "exit":
        print("\nThank you for using the chatbot!")
        break

    if not question.strip():
        print("Please enter a question.")
        continue

    try:
        response = client.interactions.create(
            model="gemini-3.8-flash",
            input=question
        )

        print("\nAI:")
        print(response.output_text)

    except Exception as error:
        print("\nSomething went wrong:", error)
