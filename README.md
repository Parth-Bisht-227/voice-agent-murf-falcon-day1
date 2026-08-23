# Day 4 — Active Recall Coding Tutor

A multi-persona voice tutor for learning by explanation, retrieval, and
teach-back, built for Day 4 of the **Murf AI 10-Day Voice Agents Challenge**.

## Overview

The tutor routes learners between three focused study modes. A coordinator
manages the conversation, specialists teach or assess the learner, and LiveKit
handoffs preserve recent context. Its JSON curriculum is easy to extend.

## What It Does

- Welcomes the learner through a central coordinator and presents three modes.
- Offers Learn Mode for explanations, Quiz Mode for retrieval practice, and
  Teach-Back Mode for learner explanations and grading.
- Assigns Matthew, Alicia, and Ken as distinct voices for the three study roles.
- Preserves recent conversation context during LiveKit agent handoffs.
- Loads concept summaries and sample questions from an editable JSON file.
- Supports real-time voice, chat, and transcripts through the LiveKit web client.

## Conversation Flow

1. The Coordinator welcomes the learner and offers Learn, Quiz, or Teach-Back.
2. The learner chooses a mode and is introduced to its specialist persona.
3. The specialist retrieves the relevant curriculum details and runs the activity.
4. Recent chat context follows the learner when an agent handoff occurs.
5. The learner can return to the Coordinator and choose another mode.

## Voice AI Stack

| Layer | Technology |
| --- | --- |
| Orchestration | LiveKit Agents for Python with multi-agent handoffs |
| Speech to text | Deepgram Nova-3 |
| Language model | Google Gemini 2.5 Flash |
| Text to speech | Murf Falcon via the Murf LiveKit plugin |
| Tutor voices | `en-US-matthew`, `en-US-alicia`, and `en-US-ken` |
| Voice activity detection | Silero VAD |
| Web app | Next.js 15, React 19, TypeScript, Tailwind CSS, LiveKit Components |
| Curriculum | Local JSON loaded by `src/agent.py` |

## Project Structure

```text
.
├── backend/
│   ├── src/
│   │   └── agent.py                    # Active tutor agents and LiveKit entrypoint
│   ├── shared-data/
│   │   └── day4_tutor_content.json     # Concepts, summaries, and quiz questions
│   └── pyproject.toml
├── frontend/
│   └── components/                     # Voice controls, transcript, and session UI
```

## Getting Started

### 1. Clone This Branch

```bash
git clone --branch day-4-active-recall --single-branch \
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

- “I want to learn about loops.”
- “Quiz me on the concepts you have.”
- “Let me teach back what a variable is.”
- “Take me back to the main menu.”

## Demo Scope and Data

The bundled curriculum contains two concepts: Variables and Loops. Add entries
to `backend/shared-data/day4_tutor_content.json` to expand it. Quiz feedback and
teach-back grading are generated during the conversation and are not persisted;
this branch is a focused challenge prototype rather than a learning-management
system.

---

Built by [Parth Bisht](https://github.com/Parth-Bisht-227) for the Murf AI 10-Day Voice Agents Challenge.
