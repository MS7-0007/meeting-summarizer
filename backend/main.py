"""
Meeting Summarizer - Backend
-----------------------------
FastAPI backend that:
  1. Accepts an uploaded meeting audio file
  2. Transcribes it using OpenAI's Whisper API
  3. Sends the transcript to an LLM (GPT) to generate a summary + action items
  4. Returns transcript + summary + action items as JSON

Run with:
    uvicorn main:app --reload --port 8000
"""

import os
import shutil
import tempfile
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from openai import OpenAI

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    raise RuntimeError(
        "OPENAI_API_KEY is not set. Copy .env.example to .env and add your key."
    )

client = OpenAI(api_key=OPENAI_API_KEY)

ALLOWED_EXTENSIONS = {".mp3", ".wav", ".m4a", ".mp4", ".mpeg", ".mpga", ".webm"}
MAX_FILE_SIZE_MB = 25

app = FastAPI(title="Meeting Summarizer API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

SUMMARY_PROMPT = (
    "Summarize this meeting transcript into key decisions and action items."
)


def transcribe_audio(file_path: str) -> str:
    with open(file_path, "rb") as audio_file:
        transcript = client.audio.transcriptions.create(
            model="whisper-1",
            file=audio_file,
        )
    return transcript.text


def summarize_transcript(transcript: str) -> str:
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a helpful assistant that writes clear, "
                    "well-structured meeting summaries."
                ),
            },
            {
                "role": "user",
                "content": f"{SUMMARY_PROMPT}\n\nTranscript:\n{transcript}",
            },
        ],
        temperature=0.3,
    )
    return response.choices[0].message.content


@app.get("/")
def health_check():
    return {"status": "ok", "message": "Meeting Summarizer API is running"}


@app.post("/summarize")
async def summarize_meeting(file: UploadFile = File(...)):
    ext = Path(file.filename).suffix.lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported file type '{ext}'. Allowed: {sorted(ALLOWED_EXTENSIONS)}",
        )

    with tempfile.NamedTemporaryFile(delete=False, suffix=ext) as tmp:
        shutil.copyfileobj(file.file, tmp)
        tmp_path = tmp.name

    size_mb = os.path.getsize(tmp_path) / (1024 * 1024)
    if size_mb > MAX_FILE_SIZE_MB:
        os.remove(tmp_path)
        raise HTTPException(
            status_code=400,
            detail=f"File too large ({size_mb:.1f} MB). Max is {MAX_FILE_SIZE_MB} MB.",
        )

    try:
        transcript_text = transcribe_audio(tmp_path)
        summary_text = summarize_transcript(transcript_text)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
    finally:
        os.remove(tmp_path)

    return {
        "transcript": transcript_text,
        "summary": summary_text,
    }
