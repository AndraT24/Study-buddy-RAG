from dotenv import load_dotenv
load_dotenv()
 
import os
from groq import Groq 
from google import genai
"""
clientGroq = Groq(api_key=os.environ.get("GROQ_API_KEY"))
chatCompletion = clientGroq.chat.completions.create(
    
    messages = [
        {
            "role":"user",
            "content": "", #here will be entered what the user is asking with data from vector db
        }
    ],
    model = "llama-3.1-8b-instant",
)

print(chatCompletion.choices[0].message.content)

"""

clientGemini = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))






