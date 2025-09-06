from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import uvicorn
import time

# Simple FastAPI app for testing
app = FastAPI(
    title="Human-Like Chatbot API",
    description="A sophisticated conversational AI with memory and empathy",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "Human-Like Chatbot API is running!", "status": "healthy"}

@app.get("/health/")
async def health_check():
    return {
        "status": "healthy",
        "message": "Chatbot API is operational",
        "version": "1.0.0"
    }

# Chat endpoints
@app.post("/api/chat/message")
async def send_message(request: dict):
    user_message = request.get("message", "")
    user_id = request.get("user_id", "demo-user")
    session_id = request.get("session_id", f"session_{int(time.time())}")
    
    return {
        "response": f"Hello! You said: '{user_message}'. I'm a human-like chatbot ready to help!",
        "session_id": session_id,
        "user_id": user_id,
        "tone_used": "friendly",
        "emotion_detected": "neutral",
        "memory_recalled": [],
        "tokens_used": 50,
        "response_time": 0.5
    }

@app.get("/api/chat/sessions/{user_id}")
async def get_user_sessions(user_id: str):
    return []

@app.get("/api/chat/history/{session_id}")
async def get_chat_history(session_id: str):
    return []

@app.delete("/api/chat/sessions/{session_id}")
async def delete_session(session_id: str):
    return {"message": "Session deleted successfully"}

@app.get("/api/chat/analytics/{user_id}")
async def get_analytics(user_id: str):
    return {
        "user_profile": {},
        "conversation_stats": {"total_messages": 0},
        "personality_insights": {},
        "memory_stats": {}
    }

# User endpoints
@app.post("/api/users/")
async def create_user(user_data: dict):
    return {
        "user_id": user_data.get("user_id", "demo-user"),
        "name": user_data.get("name"),
        "email": user_data.get("email"),
        "created_at": "2025-01-06T02:54:00Z"
    }

@app.get("/api/users/{user_id}")
async def get_user(user_id: str):
    return {
        "user_id": user_id,
        "name": None,
        "email": None,
        "created_at": "2025-01-06T02:54:00Z"
    }

@app.put("/api/users/{user_id}")
async def update_user(user_id: str, user_data: dict):
    return {
        "user_id": user_id,
        "name": user_data.get("name"),
        "email": user_data.get("email"),
        "updated_at": "2025-01-06T02:54:00Z"
    }

@app.get("/api/users/{user_id}/profile")
async def get_user_profile(user_id: str):
    return {"user_id": user_id, "profile": {}}

@app.get("/api/users/{user_id}/memories")
async def get_user_memories(user_id: str):
    return {"memories": []}

@app.get("/docs")
async def get_docs():
    return {"message": "API Documentation available at /docs"}

if __name__ == "__main__":
    print("🚀 Starting Human-Like Chatbot API...")
    print("📡 Server will be available at: http://localhost:8000")
    print("📚 API Documentation at: http://localhost:8000/docs")
    uvicorn.run(
        "simple_server:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
