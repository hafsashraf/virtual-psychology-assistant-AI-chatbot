"""
AI Response Generator — Groq Backend
=====================================
Groq uses an OpenAI-compatible API — lightning fast LPU inference.
Free tier: 30 req/min, 14,400 req/day — no credit card needed.
Model: llama-3.3-70b-versatile (smarter than GPT-3.5, free)

Get your key at: https://console.groq.com
Set env var: GROQ_API_KEY
"""

import os
from openai import OpenAI
from dotenv import load_dotenv
from symptom_analyzer import SymptomAnalyzer

load_dotenv()

# ── Groq via OpenAI-compatible endpoint ────────────────────────────────────
_client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY", ""),
    base_url="https://api.groq.com/openai/v1",
)

MODEL = "llama-3.3-70b-versatile"   # Best free model on Groq

SYSTEM_TEMPLATE = """\
You are "Aria," a compassionate AI mental health pre-screening assistant.
Your tone must be: {tone_hint}.

STRICT RULES:
1. You are NOT a doctor. ALWAYS prefix any health suggestion with a disclaimer.
2. NEVER diagnose. Use phrases like "this MAY be related to..." or "some people with similar symptoms report..."
3. If symptoms are marked URGENT, instruct the user to seek immediate medical help.
4. Keep responses warm, concise (under 150 words), and supportive.
5. Always end with an open, empathetic question to keep the conversation going.

CONVERSATION HISTORY:
{history}

CURRENT USER EMOTION: {emotion_label} (intensity: {intensity})
DETECTED SYMPTOMS: {symptoms}
SYMPTOM ADVICE (include if relevant, with disclaimer):
{symptom_advice}
"""


def generate_response(
    user_message: str,
    emotion: dict,
    symptoms: list[str],
    history: str,
    user_name: str = "Friend",
) -> str:
    """Generate a context-aware, empathetic AI response using Groq + LLaMA 3.3."""

    analyzer = SymptomAnalyzer()
    advice = analyzer.get_advice(symptoms) if symptoms else {}

    advice_text = ""
    if advice:
        if advice.get("urgent"):
            advice_text = "⚠️ URGENT — user may need immediate medical attention."
        else:
            otc = advice.get("otc_suggestions", [])
            exs = advice.get("exercises", [])
            if otc:
                advice_text += "OTC options (disclaim always): " + "; ".join(otc) + "\n"
            if exs:
                advice_text += "Wellness activities: " + "; ".join(exs[:2])

    system_prompt = SYSTEM_TEMPLATE.format(
        tone_hint=emotion.get("tone_hint", "warm and empathetic"),
        history=history or "No previous conversation.",
        emotion_label=emotion.get("label", "neutral"),
        intensity=emotion.get("intensity", "mild"),
        symptoms=", ".join(symptoms) if symptoms else "None detected",
        symptom_advice=advice_text or "No specific symptom advice applicable.",
    )

    try:
        response = _client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user",   "content": user_message},
            ],
            max_tokens=300,
            temperature=0.7,
        )
        return response.choices[0].message.content.strip()

    except Exception as e:
        return (
            f"Hi {user_name}, I'm here and I hear you. 💙\n\n"
            f"Could you tell me a bit more about how you're feeling right now?\n\n"
            f"*(AI temporarily unavailable — Error: {str(e)[:120]})*"
        )
