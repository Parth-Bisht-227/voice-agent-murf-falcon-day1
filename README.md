# Day 3 — Daily Wellness Companion

A supportive voice agent for short daily check-ins, built for Day 3 of the
**Murf AI 10-Day Voice Agents Challenge**.

## Overview

The companion turns a voice conversation into a structured check-in: it listens
for mood, energy, and priorities, offers grounded encouragement, and saves a
recap for future sessions. It supports reflection and planning, not medical advice.

## What It Does

- Conducts a warm, one-question-at-a-time wellness check-in.
- Records a free-form mood and an optional 1–10 mood score.
- Captures the user's current energy level.
- Keeps up to three practical objectives for the day.
- Suggests small, approachable actions such as short breaks or five-minute walks.
- Summarizes and saves completed check-ins to a local JSON history.
- References the latest check-in and summarizes recent entries for continuity.
- Supports real-time voice, chat, and transcripts through the LiveKit web client.

## Conversation Flow

1. The companion opens a short check-in and may reference the latest saved entry.
2. It asks how the user is feeling and records the response.
3. It asks about energy, then collects one to three objectives.
4. The user confirms that the check-in is complete.
5. The agent reads back a brief recap and appends it to the wellness log.

## Voice AI Stack

| Layer | Technology |
| --- | --- |
| Orchestration | LiveKit Agents for Python |
| Speech to text | Deepgram Nova-3 |
| Language model | Google Gemini 2.5 Flash |
| Text to speech | Murf Falcon via the Murf LiveKit plugin, using `en-US-matthew` |
| Turn handling | Silero VAD and LiveKit Multilingual Turn Detector |
| Audio cleanup | LiveKit BVC background voice cancellation |
| Web app | Next.js 15, React 19, TypeScript, Tailwind CSS, LiveKit Components |
| Storage | Local JSON through `wellness_manager.py` |

## Project Structure

```text
.
├── backend/
│   ├── src/
│   │   ├── agent.py              # Active wellness agent and LiveKit entrypoint
│   │   └── wellness_manager.py   # Check-in model, history, and summaries
│   ├── wellness_log.json         # Local check-in history
│   └── pyproject.toml
├── frontend/
│   ├── components/               # Voice controls, transcript, and session UI
│   └── app-config.ts             # Wellness branding and interface options
└── start_app.sh                  # Starts all local services on Unix-like systems
```

## Getting Started

### 1. Clone This Branch

```bash
git clone --branch day-3-wellness --single-branch \
  https://github.com/Parth-Bisht-227/voice-agent-murf-falcon-10-day-challenge.git
cd voice-agent-murf-falcon-10-day-challenge
```

### 2. Install Prerequisites

- Python 3.9 or newer and the [`uv`](https://docs.astral.sh/uv/) package manager
- Node.js 18 or newer and `pnpm`
- A LiveKit Cloud project, or `livekit-server` for local development
- API credentials for Google Gemini, Murf, and Deepgram

### 3. Configure the Backend

```bash
cd backend
cp .env.example .env.local
uv sync
uv run python src/agent.py download-files
```

Set these values in `backend/.env.local`:

```dotenv
LIVEKIT_URL=ws://127.0.0.1:7880
LIVEKIT_API_KEY=devkey
LIVEKIT_API_SECRET=secret
GOOGLE_API_KEY=your_google_api_key
MURF_API_KEY=your_murf_api_key
DEEPGRAM_API_KEY=your_deepgram_api_key
```

### 4. Configure the Frontend

```bash
cd ../frontend
cp .env.example .env.local
pnpm install
```

`frontend/.env.local` needs the same LiveKit connection values:

```dotenv
LIVEKIT_URL=ws://127.0.0.1:7880
LIVEKIT_API_KEY=devkey
LIVEKIT_API_SECRET=secret
```

### 5. Run the App

For local LiveKit, start the three services in separate terminals from the
repository root:

```bash
# Terminal 1
livekit-server --dev

# Terminal 2
cd backend && uv run python src/agent.py dev

# Terminal 3
cd frontend && pnpm dev
```

Open [http://localhost:3000](http://localhost:3000), allow microphone access,
and start the call.

For LiveKit Cloud, replace the LiveKit values in both `.env.local` files with
your cloud `wss://` URL and project credentials. Run only the backend and
frontend commands; a local server is not needed.

## Example Prompts

- “I'd like to do my daily check-in.”
- “I'm feeling focused, around a seven out of ten.”
- “My priorities are finishing the proposal and taking a short walk.”
- “Can you summarize my recent check-ins?”

## Demo Scope and Data

Check-ins are stored in `backend/wellness_log.json`. The branch includes sample
entries, so clear the `entries` array if you want a fresh history. This local
file is suitable for a challenge demo, but it is not a private, multi-user data
store. The companion does not diagnose conditions or replace professional care.

---

Built by [Parth Bisht](https://github.com/Parth-Bisht-227) for the Murf AI 10-Day Voice Agents Challenge.
