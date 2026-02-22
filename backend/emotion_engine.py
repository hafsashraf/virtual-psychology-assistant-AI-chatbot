"""
Emotion Detection Engine
========================
Uses VADER (valence-aware dictionary) for fast, rule-based sentiment scoring
and maps compound scores to clinical emotion labels.

Install:  pip install vaderSentiment spacy
          python -m spacy download en_core_web_sm
"""

from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from dataclasses import dataclass, asdict
from typing import Optional
import spacy


@dataclass
class EmotionResult:
    label: str          # e.g. "anxious", "neutral", "hopeful"
    valence: str        # "positive" | "negative" | "neutral"
    compound_score: float
    intensity: str      # "mild" | "moderate" | "severe"
    tone_hint: str      # Hints for response generator


class EmotionAnalyzer:
    """
    Analyses a piece of text and returns a structured EmotionResult.
    The compound score from VADER ranges from -1 (most negative) to +1 (most positive).
    """

    EMOTION_MAP = [
        # (min_compound, max_compound, label, valence, intensity, tone_hint)
        (-1.00, -0.65, "devastated",  "negative", "severe",   "compassionate, gentle, crisis-aware"),
        (-0.65, -0.40, "anxious",     "negative", "moderate", "reassuring, calm, grounding"),
        (-0.40, -0.15, "sad",         "negative", "mild",     "empathetic, warm, supportive"),
        (-0.15,  0.15, "neutral",     "neutral",  "mild",     "informative, balanced"),
        ( 0.15,  0.40, "content",     "positive", "mild",     "encouraging, affirming"),
        ( 0.40,  0.65, "hopeful",     "positive", "moderate", "uplifting, motivational"),
        ( 0.65,  1.01, "joyful",      "positive", "mild",     "celebratory, warm"),
    ]

    # spaCy-based keyword overrides (emotion-specific words missed by VADER)
    KEYWORD_OVERRIDES: dict[str, str] = {
        "panic": "anxious",
        "numb": "devastated",
        "empty": "sad",
        "hopeless": "devastated",
        "worthless": "devastated",
        "overwhelm": "anxious",
        "exhausted": "sad",
        "grateful": "hopeful",
        "better": "content",
    }

    def __init__(self):
        self._vader = SentimentIntensityAnalyzer()
        try:
            self._nlp = spacy.load("en_core_web_sm")
        except OSError:
            self._nlp = None  # Graceful degradation if model not installed

    def analyze(self, text: str) -> dict:
        scores = self._vader.polarity_scores(text)
        compound = scores["compound"]

        # Determine label from compound score
        label, valence, intensity, tone_hint = "neutral", "neutral", "mild", "balanced"
        for min_c, max_c, lbl, val, intens, hint in self.EMOTION_MAP:
            if min_c <= compound < max_c:
                label, valence, intensity, tone_hint = lbl, val, intens, hint
                break

        # Apply keyword overrides via spaCy tokenization
        if self._nlp:
            doc = self._nlp(text.lower())
            for token in doc:
                if token.lemma_ in self.KEYWORD_OVERRIDES:
                    override = self.KEYWORD_OVERRIDES[token.lemma_]
                    # Only downgrade, not upgrade (safety-first)
                    if valence != "negative":
                        label = override

        result = EmotionResult(
            label=label,
            valence=valence,
            compound_score=round(compound, 4),
            intensity=intensity,
            tone_hint=tone_hint,
        )
        return asdict(result)
