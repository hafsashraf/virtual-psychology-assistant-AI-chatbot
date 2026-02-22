"""
Symptom Analyzer
================
Uses spaCy + a custom symptom lexicon to extract symptom entities
from free-form text. Maps symptoms to basic health categories.

⚠️ NOT A DIAGNOSTIC TOOL — For informational triage only.
"""

import spacy
from typing import Optional


# ── Symptom Lexicon ────────────────────────────────────────────────────────
SYMPTOM_LEXICON: dict[str, dict] = {
    # Physical
    "headache":       {"category": "neurological", "severity": "mild"},
    "migraine":       {"category": "neurological", "severity": "moderate"},
    "fever":          {"category": "infection",    "severity": "moderate"},
    "nausea":         {"category": "gastrointestinal", "severity": "mild"},
    "vomiting":       {"category": "gastrointestinal", "severity": "moderate"},
    "fatigue":        {"category": "general",      "severity": "mild"},
    "chest pain":     {"category": "cardiac",      "severity": "severe"},
    "shortness of breath": {"category": "respiratory", "severity": "severe"},
    "dizziness":      {"category": "neurological", "severity": "mild"},
    "insomnia":       {"category": "sleep",        "severity": "moderate"},
    "back pain":      {"category": "musculoskeletal", "severity": "mild"},
    "stomach pain":   {"category": "gastrointestinal", "severity": "mild"},
    "rash":           {"category": "dermatological", "severity": "mild"},
    # Mental / Emotional (clinically-framed)
    "anxiety":        {"category": "mental_health", "severity": "moderate"},
    "depression":     {"category": "mental_health", "severity": "moderate"},
    "panic attack":   {"category": "mental_health", "severity": "severe"},
    "stress":         {"category": "mental_health", "severity": "mild"},
    "intrusive thoughts": {"category": "mental_health", "severity": "moderate"},
    "mood swings":    {"category": "mental_health", "severity": "moderate"},
    "concentration":  {"category": "cognitive",    "severity": "mild"},
    "memory loss":    {"category": "cognitive",    "severity": "moderate"},
}

# OTC Suggestions mapped to low-severity physical categories
# ⚠️ Always shown with disclaimer
OTC_MAP: dict[str, str] = {
    "neurological":      "Paracetamol (acetaminophen) for mild headaches. See a doctor if persisting >2 days.",
    "gastrointestinal":  "Antacids or oral rehydration salts for mild stomach upset.",
    "general":           "Ensure hydration and rest. Vitamin C / B-complex supplements may help.",
    "sleep":             "Melatonin (low dose, short-term) for mild sleep disruption.",
    "musculoskeletal":   "Ibuprofen (if not contraindicated) for mild muscle/joint pain.",
    "dermatological":    "Hydrocortisone 0.5% cream for minor rashes. See a doctor if spreading.",
}

EXERCISE_MAP: dict[str, list[str]] = {
    "mental_health": [
        "🧘 5-min box breathing: inhale 4s, hold 4s, exhale 4s, hold 4s",
        "🚶 10-min mindful walk — focus on sensory details",
        "📓 Journaling: write 3 things you're grateful for",
    ],
    "neurological": [
        "💧 Hydrate and rest in a dark, quiet room",
        "🧘 Progressive muscle relaxation",
    ],
    "general": [
        "🏃 Light aerobic exercise (20 min walk) to boost energy",
        "😴 Sleep hygiene: maintain consistent bedtime",
    ],
    "cognitive": [
        "🎯 Single-tasking: focus on one task at a time for 25 minutes (Pomodoro)",
        "🎮 Cognitive games: puzzles, memory cards",
    ],
    "sleep": [
        "🌙 No screens 30 min before bed",
        "☕ Avoid caffeine after 2 PM",
        "🧘 4-7-8 breathing before sleep",
    ],
}


class SymptomAnalyzer:
    def __init__(self):
        try:
            self._nlp = spacy.load("en_core_web_sm")
        except OSError:
            self._nlp = None

    def extract(self, text: str) -> list[str]:
        """Extract symptom keywords from text using lexicon matching."""
        text_lower = text.lower()
        found = []
        for symptom in SYMPTOM_LEXICON:
            if symptom in text_lower:
                found.append(symptom)
        return found

    def get_advice(self, symptoms: list[str]) -> dict:
        """Map symptoms to categories and generate health advice."""
        categories = set()
        severity_scores = {"mild": 1, "moderate": 2, "severe": 3}
        max_severity = "mild"

        for symptom in symptoms:
            if symptom in SYMPTOM_LEXICON:
                info = SYMPTOM_LEXICON[symptom]
                categories.add(info["category"])
                if severity_scores.get(info["severity"], 0) > severity_scores.get(max_severity, 0):
                    max_severity = info["severity"]

        otc_suggestions = []
        exercises = []
        for cat in categories:
            if cat in OTC_MAP and max_severity != "severe":
                otc_suggestions.append(OTC_MAP[cat])
            if cat in EXERCISE_MAP:
                exercises.extend(EXERCISE_MAP[cat])

        urgent = max_severity == "severe" or "cardiac" in categories or "respiratory" in categories

        return {
            "categories": list(categories),
            "max_severity": max_severity,
            "urgent": urgent,
            "otc_suggestions": list(set(otc_suggestions)),
            "exercises": list(set(exercises)),
        }
