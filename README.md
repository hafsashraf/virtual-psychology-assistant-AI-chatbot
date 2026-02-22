# Virtual Psychology 🧠

An AI-driven mental health and medical pre-screening chatbot built with FastAPI + React.

---

## ⚠️ IMPORTANT DISCLAIMER
This application is **NOT** a licensed medical or psychological service. All content is for **informational and educational purposes only**. Always consult a qualified healthcare professional. In a crisis, contact emergency services immediately.

---

## Architecture Overview

```
User Input → Emotion Engine (VADER + spaCy)
           → Crisis Detector (JSON ruleset)
           → Symptom Analyzer (NER + lexicon)
           → Memory Store (LangChain)
           → LLM Response Generator (GPT-4o-mini)
           → React UI (Chat + Mood Dashboard)
```

---

## Project Structure

```
VPA/
├── backend/
│   ├── main.py                  # FastAPI app
│   ├── emotion_engine.py        # Emotion Detection (VADER + spaCy)
│   ├── symptom_analyzer.py      # Symptom NER + OTC + Exercise advice
│   ├── crisis_engine.py         # Crisis Detection + Safe Escalation
│   ├── memory_store.py          # LangChain session memory + mood log
│   ├── response_generator.py    # LLM response (LangChain + OpenAI)
│   ├── crisis_rules.json        # Red-flag keywords + protocols
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── App.jsx              # Root component
│   │   ├── App.css              # Global styles (Warm Minimalist Dark)
│   │   ├── main.jsx             # React entry point
│   │   └── components/
│   │       ├── ChatWindow.jsx   # Chat interface
│   │       ├── MoodDashboard.jsx # Mood analytics dashboard
│   │       └── Sidebar.jsx      # Navigation + crisis links
│   ├── index.html
│   ├── package.json
│   └── vite.config.js
└── README.md
```

---

## Setup Instructions

### 1. Backend

```bash
cd backend

# Create virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Mac/Linux

# Install dependencies
pip install -r requirements.txt

# Download spaCy model
python -m spacy download en_core_web_sm

# Create .env file
echo OPENAI_API_KEY=your_key_here > .env

# Run server
uvicorn main:app --reload
```

### 2. Frontend

```bash
cd frontend
npm install
npm run dev
```

Open: **http://localhost:3000**

---

## NLP Decision: spaCy + VADER + LangChain

| Component | Technology | Reason |
|-----------|-----------|--------|
| Emotion Detection | VADER + spaCy | VADER: fast, no training needed, excellent for social/conversational text. spaCy: keyword override via lemmatization |
| Symptom NER | spaCy + Custom Lexicon | Precise entity control over a medical symptom vocabulary |
| Memory | LangChain ConversationBufferWindowMemory | Session context with configurable window, pluggable to Redis/Vector DB |
| LLM | GPT-4o-mini via LangChain | Cost-effective, high quality; swap for local Ollama/LLaMA for offline use |

---

## Crisis Protocol

Three escalation levels defined in `crisis_rules.json`:

| Level | Description | Example Triggers |
|-------|-------------|-----------------|
| LEVEL_1_PASSIVE | Passive ideation | "worthless", "hopeless" |
| LEVEL_2_ACTIVE | Active intent | "I want to kill myself" |
| LEVEL_3_IMMINENT | Imminent action | "I took too many pills" |

All levels immediately surface:
- 🆘 Emergency contact numbers
- 🧘 Grounding techniques (54321, Box Breathing)
- 💙 Warm, non-clinical language

---

## Emergency Contacts (Built-in)

| Service | Contact |
|---------|---------|
| Pakistan Emergency | 1122 / 115 |
| Umang (Pakistan) | 0317-4288665 |
| Crisis Text Line | Text HOME to 741741 |
| Befrienders Worldwide | befrienders.org |
| Samaritans UK | 116 123 |
| 988 Lifeline (USA) | 988 |
