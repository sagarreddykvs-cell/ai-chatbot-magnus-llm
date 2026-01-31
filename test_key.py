import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

genai.configure(api_key=api_key)

with open("model_list.txt", "w") as f:
    try:
        f.write(f"Testing key: {api_key[:10]}...\n")
        models = genai.list_models()
        for m in models:
            f.write(f"- {m.name}\n")
    except Exception as e:
        f.write(f"Error: {e}\n")
