from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def ask_islamic_question(question):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "You are a knowledgeable Islamic assistant."},
            {"role": "user", "content": question}
        ]
    )
    print(response.choices[0].message.content)

ask_islamic_question("What are the five pillars of Islam?")
