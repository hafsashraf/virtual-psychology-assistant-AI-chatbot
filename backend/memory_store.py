"""
Session Memory Store
====================
Lightweight in-process session memory (no LangChain dependency required).
Stores message history and mood log per session.

For production: replace dict storage with Redis or PostgreSQL.
"""

from datetime import datetime


class SessionMemory:
    """
    Manages per-session conversation context and mood history.
    No external dependencies — pure Python.
    """

    def __init__(self, session_id: str, window_size: int = 10):
        self.session_id = session_id
        self.window_size = window_size
        self.messages: list[dict] = []
        self._mood_log: list[dict] = []

    # ── Message Management ─────────────────────────────────────────────────
    def add_message(self, role: str, content: str) -> None:
        self.messages.append({
            "role": role,
            "content": content,
            "timestamp": datetime.utcnow().isoformat(),
        })

    def get_context_string(self) -> str:
        """Return last N messages as a conversation string for the LLM prompt."""
        recent = self.messages[-self.window_size:]
        lines = []
        for msg in recent:
            prefix = "User" if msg["role"] == "user" else "Assistant"
            lines.append(f"{prefix}: {msg['content']}")
        return "\n".join(lines)

    # ── Mood Tracking ──────────────────────────────────────────────────────
    def log_mood(self, emotion: dict) -> None:
        self._mood_log.append({
            "timestamp": datetime.utcnow().isoformat(),
            "label": emotion.get("label", "neutral"),
            "valence": emotion.get("valence", "neutral"),
            "compound_score": emotion.get("compound_score", 0.0),
            "intensity": emotion.get("intensity", "mild"),
        })

    def get_mood_history(self) -> list[dict]:
        return self._mood_log

    def get_mood_summary(self) -> dict:
        if not self._mood_log:
            return {"average_score": 0.0, "dominant_emotion": "neutral", "total_entries": 0}
        scores = [e["compound_score"] for e in self._mood_log]
        avg = sum(scores) / len(scores)
        label_counts: dict[str, int] = {}
        for e in self._mood_log:
            lbl = e["label"]
            label_counts[lbl] = label_counts.get(lbl, 0) + 1
        dominant = max(label_counts, key=label_counts.get)
        return {
            "average_score": round(avg, 4),
            "dominant_emotion": dominant,
            "total_entries": len(self._mood_log),
        }

    def log_symptoms(self, symptoms: list[str]) -> None:
        if self._mood_log:
            self._mood_log[-1]["symptoms"] = symptoms
