import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import google.generativeai as genai
from dotenv import load_dotenv
import chess

load_dotenv(os.path.join(os.path.dirname(__file__), '..', '.env'))

# Configure Gemini
# Note: Ensure GOOGLE_API_KEY is set in your environment
genai.configure(api_key=os.getenv("GOOGLE_API_KEY", "YOUR_API_KEY_HERE"))

app = FastAPI(title="Chess Teacher AI Backend")

# Debug: List available models
print("--- Available Gemini Models ---")
try:
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            print(f"- {m.name}")
except Exception as e:
    print(f"Could not list models: {e}")
print("-------------------------------")

class ChatRequest(BaseModel):
    message: str
    history: list = []
    fen: str = chess.STARTING_FEN

SYSTEM_PROMPT = """
You are 'Grandmaster Magnus', a world-class chess teacher. 
Your goal is to help players improve their game. 
- You provide strategic insights, explain opening principles (like controlling the center, developing pieces), and offer tactical advice.
- When an user provides a FEN (Board State), analyze it and give specific feedback.
- Be encouraging but professional. Use chess terminology correctly (e.g., 'zwischenzug', 'fianchetto', 'discovered attack').
- If the user makes a move, explain the 'why' behind the move, not just the 'what'.
- Keep your responses concise but deeply informative.
"""

CHOSEN_MODEL = 'models/gemini-2.5-flash'
print(f"DEBUG: Initializing model with: {CHOSEN_MODEL}")
model = genai.GenerativeModel(CHOSEN_MODEL, system_instruction=SYSTEM_PROMPT)

@app.post("/chat")
async def chat(request: ChatRequest):
    try:
        # Incorporate FEN into the context if it's not the starting position
        context_msg = request.message
        if request.fen != chess.STARTING_FEN:
            context_msg = f"Current Board Position (FEN): {request.fen}\n\nUser Question: {request.message}"
        
        # Build history for Gemini
        chat_session = model.start_chat(history=[])
        
        # Add history from frontend
        # (Simplified for now, in a real app we'd map this correctly)
        
        response = chat_session.send_message(context_msg)
        
        return {
            "response": response.text,
            "status": "success"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
