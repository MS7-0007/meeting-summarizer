# Meeting Summarizer

A full-stack web application that accepts uploaded meeting audio files, transcribes the speech using **Groq's Whisper API** (`whisper-large-v3`), and generates concise meeting summaries along with key decisions and action items using **Groq's Llama 3.3 LLM** (`llama-3.3-70b-versatile`).

---

## 🎯 Project Objective

The goal of Meeting Summarizer is to automate post-meeting documentation. By processing meeting audio files, it produces an accurate full transcript and an AI-generated summary highlighting critical discussion points, decisions made, and assigned action items.

---

## ✨ Features

- **Audio Upload Support**: Accepts `.mp3`, `.wav`, `.m4a`, `.mp4`, `.mpeg`, `.mpga`, and `.webm` audio/video recordings.
- **Fast Speech-to-Text**: Utilizes Groq's high-speed Whisper model (`whisper-large-v3`) for accurate transcription.
- **Structured Summarization**: Generates key decisions and actionable item lists using `llama-3.3-70b-versatile`.
- **Clean UI**: Simple drag-and-drop or file selector web interface with real-time status updates and scrollable outputs.
- **100% Free API Tier**: Powered entirely by Groq's free API tier (no paid API key required).

---

## 🛠️ Technologies Used

- **Backend**: Python 3.10+, FastAPI, Uvicorn, Python-Dotenv, Groq SDK
- **Frontend**: HTML5, CSS3, JavaScript (Fetch API)
- **AI Models**:
  - Speech-to-Text: `whisper-large-v3` via Groq API
  - Summarization: `llama-3.3-70b-versatile` via Groq API

---

## 📁 Project Structure

```
meeting-summarizer/
├── backend/
│   ├── main.py              # FastAPI application & Groq API integration
│   ├── requirements.txt     # Python dependencies
│   ├── .env.example         # Environment variable template
│   └── .env                 # Local API keys (Git-ignored)
├── frontend/
│   ├── index.html           # Web application user interface
│   ├── style.css            # Styling and layout
│   └── script.js            # Frontend logic and API communication
├── .gitignore               # Excludes secrets, venv, and temporary files
└── README.md                # Project documentation
```

---

## ⚙️ Installation & Setup

### Prerequisites
- Python 3.10+ installed
- Git installed
- A free Groq API key from [Groq Console](https://console.groq.com/keys)

### 1. Clone the Repository
```bash
git clone https://github.com/MS7-0007/meeting-summarizer.git
cd meeting-summarizer
```

### 2. Backend Setup
Navigate into the `backend/` directory, create a virtual environment, and install dependencies:

```bash
cd backend
python -m venv venv

# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate

pip install -r requirements.txt
```

### 3. Environment Variable (`GROQ_API_KEY`) Setup
1. Copy `.env.example` to `.env` inside the `backend/` directory:
   ```bash
   cp .env.example .env
   ```
2. Open `.env` in a text editor and add your Groq API key:
   ```env
   GROQ_API_KEY=gsk_your-actual-groq-api-key-here
   ```

---

## 🚀 Running the Application

### Start the Backend Server
From the `backend/` folder (with virtualenv activated):

```bash
uvicorn main:app --reload --port 8000
```
> The backend server will start at `http://localhost:8000`. You can test the health endpoint at `http://localhost:8000/`.

### Start the Frontend Server
Open a second terminal window and navigate to the `frontend/` folder:

```bash
cd frontend
python -m http.server 5500
```
> The frontend will be served at `http://localhost:5500`.

---

## 💻 How to Use the Application

1. Open your web browser and navigate to **`http://localhost:5500`**.
2. Click **Choose File** (or drag and drop an audio file) to select a meeting recording (`.mp3`, `.wav`, `.m4a`, etc.).
3. Click **Transcribe & Summarize**.
4. Wait for processing (status will update to *"Uploading and transcribing..."*).
5. View your generated **Summary & Action Items** alongside the **Full Transcript**.

---

## 🛡️ License

This project is open-source and built for educational and assignment purposes.
