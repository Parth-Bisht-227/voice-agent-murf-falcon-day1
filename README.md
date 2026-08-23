# Day 6: Fraud Transaction Verification Voice Agent

> Built for Day 6 of the **10-Day AI Voice Agents Challenge** by [Murf AI](https://murf.ai/), featuring Murf Falcon text-to-speech.

## Overview

This branch presents a voice-based fraud verification workflow for the fictional **Apex Bank**. The agent acts as a calm fraud security specialist, identifies a caller, retrieves a seeded transaction case, asks the case's security question, and records whether the transaction was authorized.

The project is intentionally self-contained: cases live in a local SQLite database and every banking action is simulated. It demonstrates how a voice agent can combine a structured conversation with database-backed function tools without connecting to a real bank.

## Features

- Real-time fraud-review conversation through LiveKit
- Case-insensitive customer lookup in SQLite
- Seeded demo case for an immediately testable flow
- Security-question verification guided by the agent
- Spoken review of merchant, amount, and location
- Case outcome updates with status and notes
- LiveKit usage metrics and logging
- Browser UI plus a terminal-only console mode

## Conversation flow

1. The Apex Bank specialist asks for the caller's first name.
2. The agent retrieves an active case with `get_case_details`.
3. It asks the security question stored with that case.
4. After verification, it reads the suspicious transaction details aloud.
5. The caller confirms whether they authorized the transaction.
6. The agent uses `update_case_outcome` to mark the case `safe` or `fraudulent`.
7. It closes the simulated review with an appropriate explanation.

## Voice AI stack

| Layer | Implementation |
| --- | --- |
| Orchestration | LiveKit Agents for Python |
| Speech-to-text | Deepgram Nova-3 |
| Language model | Google Gemini 2.5 Flash |
| Text-to-speech | Murf Falcon, `en-US-matthew`, Conversation style |
| Voice activity detection | Silero VAD |
| Turn detection | LiveKit multilingual turn detector |
| Web client | Next.js 15, React 19, LiveKit Components |
| Data store | Local SQLite via Python's standard library |
| Observability | LiveKit metrics and usage collection |

## Key project files

| File | Purpose |
| --- | --- |
| `backend/src/fraud_agent.py` | Agent persona, function tools, SQLite manager, seed data, and runtime entrypoint |
| `backend/.env.example` | Backend environment template |
| `backend/.gitignore` | Keeps generated SQLite databases out of version control |
| `frontend/app/api/connection-details/route.ts` | Creates LiveKit room credentials for the web client |
| `frontend/app-config.ts` | Frontend branding and feature configuration |

The backend creates `bank_fraud.db` in its working directory on first run. If the database is empty, it inserts one mock case for **Samuel**.

## Getting started

### Prerequisites

- Python 3.9 or newer
- [uv](https://docs.astral.sh/uv/)
- Node.js 18 or newer and [pnpm](https://pnpm.io/)
- A local LiveKit server or a LiveKit Cloud project
- Google, Murf, and Deepgram API keys

### 1. Clone this branch

```bash
git clone --branch day-6-fraud-agent --single-branch https://github.com/Parth-Bisht-227/voice-agent-murf-falcon-10-day-challenge.git
cd voice-agent-murf-falcon-10-day-challenge
```

### 2. Install the backend

```bash
cd backend
uv sync
cp .env.example .env.local
```

Configure `backend/.env.local`:

```env
LIVEKIT_URL=ws://127.0.0.1:7880
LIVEKIT_API_KEY=devkey
LIVEKIT_API_SECRET=secret
GOOGLE_API_KEY=your_google_api_key
MURF_API_KEY=your_murf_api_key
DEEPGRAM_API_KEY=your_deepgram_api_key
```

The LiveKit values above match the defaults from `livekit-server --dev`. For LiveKit Cloud, replace them with the URL, API key, and secret from your project.

Download the local VAD and turn-detection model files before the first run:

```bash
uv run python src/fraud_agent.py download-files
```

## Run the agent

### Option A: Terminal conversation

From `backend/`:

```bash
uv run python src/fraud_agent.py console
```

Console mode is the quickest way to try the complete seeded scenario without the web frontend.

### Option B: Web voice interface

For a fully local setup, start the following in separate terminals.

Terminal 1 — LiveKit server:

```bash
livekit-server --dev
```

Terminal 2 — fraud agent:

```bash
cd backend
uv run python src/fraud_agent.py dev
```

Terminal 3 — frontend:

```bash
cd frontend
pnpm install
cp .env.example .env.local
pnpm dev
```

For local LiveKit, set the frontend's `LIVEKIT_URL`, `LIVEKIT_API_KEY`, and `LIVEKIT_API_SECRET` to the same three values used by the backend. With LiveKit Cloud, use the matching Cloud credentials and skip the local server command.

Open [http://localhost:3000](http://localhost:3000) and select **Start call**.

## Try the seeded scenario

The included case belongs to **Samuel**. Its security question asks for his pet's name, and the mock answer is **Shiro**.

Example responses:

- “My first name is Samuel.”
- “My pet's name is Shiro.”
- “No, I did not authorize that Amazon transaction.”
- “Yes, that purchase was mine.”

The final answer determines whether the local case is recorded as `fraudulent` or `safe`.

## Data and demo scope

`bank_fraud.db` is local demo data and persists between runs. Delete that generated file to let the application create a fresh seeded database the next time it starts.

No identity provider, payment network, bank account, or card processor is connected. A “card blocked” response is part of the simulated conversation only; the project cannot block a real card or alter a real transaction. Do not add real customer or financial information to a public deployment.

## License

This project is available under the [MIT License](LICENSE). The backend and frontend are based on MIT-licensed LiveKit starter projects.

---

Built by [Parth Bisht](https://github.com/Parth-Bisht-227) for the Murf AI Voice Agents Challenge.
