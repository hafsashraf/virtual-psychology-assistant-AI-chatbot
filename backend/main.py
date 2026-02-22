"""
Virtual Psychology — FastAPI Backend
======================================
⚠️  DISCLAIMER: This application is NOT a licensed medical service.
All suggestions are for informational purposes only. Always consult a
qualified healthcare professional for medical advice.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import uvicorn
from dotenv import load_dotenv
load_dotenv()  # ← Loads OPENAI_API_KEY from backend/.env automatically

from emotion_engine import EmotionAnalyzer
from symptom_analyzer import SymptomAnalyzer
from crisis_engine import CrisisDetector
from memory_store import SessionMemory
from response_generator import generate_response

app = FastAPI(
    title="Virtual Psychology API",
    description="AI-driven mental health pre-screening chatbot backend.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── In-memory session store (replace with Redis/DB for production) ──────────
sessions: dict[str, SessionMemory] = {}


class ChatRequest(BaseModel):
    session_id: str
    user_message: str
    user_name: Optional[str] = "Friend"


class ChatResponse(BaseModel):
    session_id: str
    emotion: dict
    is_crisis: bool
    symptoms: list[str]
    ai_response: str
    mood_history: list[dict]
    disclaimer: str = (
        "⚠️ NOT A DOCTOR — This information is for educational purposes only. "
        "Please consult a licensed healthcare professional for medical advice."
    )


@app.post("/chat", response_model=ChatResponse)
async def chat(req: ChatRequest):
    # Retrieve or create session memory
    if req.session_id not in sessions:
        sessions[req.session_id] = SessionMemory(session_id=req.session_id)
    memory = sessions[req.session_id]

    # ── Step 1: Emotion Detection ──────────────────────────────────────────
    emotion_engine = EmotionAnalyzer()
    emotion = emotion_engine.analyze(req.user_message)

    # ── Step 2: Crisis Detection ───────────────────────────────────────────
    crisis_detector = CrisisDetector()
    is_crisis, crisis_response = crisis_detector.check(req.user_message)

    if is_crisis:
        memory.log_mood(emotion)
        return ChatResponse(
            session_id=req.session_id,
            emotion=emotion,
            is_crisis=True,
            symptoms=[],
            ai_response=crisis_response,
            mood_history=memory.get_mood_history(),
        )

    # ── Step 3: Symptom Analysis ───────────────────────────────────────────
    symptom_analyzer = SymptomAnalyzer()
    symptoms = symptom_analyzer.extract(req.user_message)

    # ── Step 4: Memory Update ──────────────────────────────────────────────
    memory.add_message("user", req.user_message)
    memory.log_mood(emotion)
    history_context = memory.get_context_string()

    # ── Step 5: Generate AI Response ───────────────────────────────────────
    ai_response = generate_response(
        user_message=req.user_message,
        emotion=emotion,
        symptoms=symptoms,
        history=history_context,
        user_name=req.user_name,
    )

    memory.add_message("assistant", ai_response)

    return ChatResponse(
        session_id=req.session_id,
        emotion=emotion,
        is_crisis=False,
        symptoms=symptoms,
        ai_response=ai_response,
        mood_history=memory.get_mood_history(),
    )


@app.get("/history/{session_id}")
async def get_history(session_id: str):
    if session_id not in sessions:
        raise HTTPException(status_code=404, detail="Session not found.")
    memory = sessions[session_id]
    return {
        "session_id": session_id,
        "messages": memory.messages,
        "mood_history": memory.get_mood_history(),
    }


@app.delete("/history/{session_id}")
async def clear_history(session_id: str):
    if session_id in sessions:
        del sessions[session_id]
    return {"message": "Session cleared."}


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
