"""
Crisis Detection Engine
========================
Scans user text for red-flag keywords and semantic patterns.
On detection, immediately returns escalation response with:
  - Emergency contact numbers
  - Grounding technique
  - Safe message (no further clinical advice)

⚠️  This is a safety net, NOT a complete clinical risk assessment.
Always design systems to involve real crisis services.
"""

import json
import re
from pathlib import Path


# ── Load red-flag ruleset ──────────────────────────────────────────────────
CRISIS_RULES_PATH = Path(__file__).parent / "crisis_rules.json"

with open(CRISIS_RULES_PATH, "r", encoding="utf-8") as f:
    CRISIS_RULES: dict = json.load(f)


ESCALATION_TEMPLATE = """
🚨 **I'm really concerned about you right now, and I want you to know you're not alone.**

What you're feeling is real, and you deserve immediate, professional support.

**Please reach out to one of these resources RIGHT NOW:**

🆘 **Pakistan Emergency:** 1122 / 115
🆘 **Umang Mental Health Helpline (Pakistan):** 0317-4288665
🆘 **International Crisis Text Line:** Text HOME to 741741
🆘 **Befrienders Worldwide:** https://www.befrienders.org

---

**Grounding Technique (54321 Method) — Try this right now:**
- 👁️ Name **5 things** you can SEE
- 🤚 Name **4 things** you can TOUCH
- 👂 Name **3 things** you can HEAR
- 👃 Name **2 things** you can SMELL
- 👅 Name **1 thing** you can TASTE

---

I'm here. You don't have to go through this alone. 💙
Please contact a professional — they can truly help.
"""


class CrisisDetector:
    """
    Scans input against a JSON ruleset of red-flag patterns.
    Returns (is_crisis: bool, response: str).
    """

    def __init__(self):
        self._patterns = [
            re.compile(rf"\b{re.escape(kw)}\b", re.IGNORECASE)
            for kw in CRISIS_RULES.get("red_flag_keywords", [])
        ]
        self._phrase_patterns = [
            re.compile(re.escape(phrase), re.IGNORECASE)
            for phrase in CRISIS_RULES.get("red_flag_phrases", [])
        ]

    def check(self, text: str) -> tuple[bool, str]:
        """Returns (is_crisis, escalation_response)."""
        for pattern in self._patterns:
            if pattern.search(text):
                return True, ESCALATION_TEMPLATE.strip()

        for pattern in self._phrase_patterns:
            if pattern.search(text):
                return True, ESCALATION_TEMPLATE.strip()

        return False, ""
