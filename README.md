# Meeting Summarizer

Transcribes meeting audio and generates a clean summary with key decisions
and action items, using OpenAI Whisper (speech-to-text) and GPT (summarization).

## Setup

### Backend
cd backend
python -m venv venv
source venv/bin/activate      (Windows: venv\Scripts\activate)
pip install -r requirements.txt
cp .env.example .env          (then add your OPENAI_API_KEY)
uvicorn main:app --reload --port 8000

### Frontend
cd frontend
python -m http.server 5500
Open http://localhost:5500 in a browser.

Make sure the backend is running first, since the frontend calls
http://localhost:8000/summarize.
