import os 
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client=OpenAI(api_key=os.environ.get("API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/")

def generate_from_llm(prompt: str) -> str:
    response = client.chat.completions.create(
        model="gemini-2.5-flash",
        messages=[
            {"role": "system", "content": "You are a helpful social media content generator."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.7
    )

    return response.choices[0].message.content