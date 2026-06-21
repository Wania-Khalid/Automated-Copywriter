import os
from dotenv import load_dotenv
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
TEMPERATURE = 0.7
TOP_P = 0.9
MODEL = "llama-3.3-70b-versatile"