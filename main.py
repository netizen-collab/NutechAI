import os
import uvicorn 
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from openai import OpenAI
from dotenv import load_dotenv

# 1. Load environment variables
load_dotenv()
API_KEY = os.getenv("OPENROUTER_API_KEY")

# Check if API Key is actually loaded
if not API_KEY:
    print("❌ ERROR: OPENROUTER_API_KEY is missing from your .env file!")
    raise ValueError("API Key not found.")

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

client = OpenAI(
  base_url="https://openrouter.ai/api/v1",
  api_key=API_KEY,
)

class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    response: str

# Keep your NUTECH_CONTEXT here exactly as you had it
NUTECH_CONTEXT = """
OFFICIAL NUTECH UNIVERSITY (ISLAMABAD) KNOWLEDGE BASE [2025-2026]:
...
"""

@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    print(f"📩 Incoming request: {request.message}") # See if request arrives
    try:
        system_prompt = f"You are the NUTECH AI Assistant. Use this info:\n{NUTECH_CONTEXT}"
        
        response = client.chat.completions.create(
            model="google/gemini-2.0-flash-001",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": request.message}
            ],
            temperature=0.3
        )
        
        bot_answer = response.choices[0].message.content
        print("✅ Success: Response generated.")
        return ChatResponse(response=bot_answer)

    except Exception as e:
        # THIS IS THE MOST IMPORTANT PART:
        # This will print the ACTUAL error message in your terminal
        print(f"❌ CRITICAL ERROR: {str(e)}") 
        raise HTTPException(status_code=500, detail=str(e))

# 5. STARTUP CODE (This was missing in your original main.py)
if __name__ == "__main__":
    print("🚀 Server starting at http://127.0.0.1:8000")
    uvicorn.run(app, host="127.0.0.1", port=8000)