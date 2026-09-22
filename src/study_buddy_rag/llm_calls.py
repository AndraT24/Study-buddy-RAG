from dotenv import load_dotenv
load_dotenv()
 
import os
from groq import Groq 
from google import genai


clientGroq = Groq(api_key=os.environ.get("GROQ_API_KEY"))

def promptGroq(prompt: str) -> str:
    try:
        chatCompletion = clientGroq.chat.completions.create(
            model = "openai/gpt-oss-20b",
            messages = [
                {
                    "role":"user",
                    "content": prompt, 
                }
            ]
        )
        return chatCompletion.choices[0].message.content
    
    except Exception as e:
        print(f"LLM request failed: {e}")
        raise

clientGemini = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))






