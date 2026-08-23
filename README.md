# Day 5: Gan.ai SDR Voice Agent

> Built for Day 5 of the **10-Day AI Voice Agents Challenge** by [Murf AI](https://murf.ai/), featuring Murf Falcon text-to-speech.

## Overview

This branch contains a conversational sales development representative for Gan.ai. The agent introduces itself as **Tanushree**, answers product questions from a compact local knowledge base, and qualifies prospective customers without turning the call into a rigid form.

During a conversation, the agent gathers the lead's name, company, email, role, use case, team size, and expected timeline. When the caller is finished, it reads back a natural-language summary and saves the finalized lead locally as JSON.

## Features

- Real-time voice conversations through LiveKit
- Gan.ai product, pricing, integration, and FAQ context
- Natural lead qualification with one question at a time
- Seven-field lead capture through an agent function tool
- Spoken end-of-call summary
- Local JSON persistence when a lead is finalized
- Indian English Murf voice with background voice cancellation
- Browser UI plus a terminal-only console mode

## Conversation flow

1. Tanushree welcomes the visitor and asks what they want to build with video.
2. The agent answers relevant questions using the bundled Gan.ai context.
3. Lead details are collected naturally as they arise:
   - Name
   - Company
   - Email
   - Role
   - Use case
   - Team size
   - Timeline
4. Each new detail updates the in-memory lead record.
5. When the caller is done, the agent summarizes the conversation.
6. The finalized lead is appended to `leads_db.json`.

## Voice AI stack

| Layer | Implementation |
| --- | --- |
| Orchestration | LiveKit Agents for Python |
| Speech-to-text | Deepgram Nova-3 |
| Language model | Google Gemini 2.5 Flash |
| Text-to-speech | Murf Falcon, `en-IN-tanushree`, Promo style |
| Voice activity detection | Silero VAD |
| Turn detection | LiveKit multilingual turn detector |
| Noise cancellation | LiveKit BVC |
| Web client | Next.js 15, React 19, LiveKit Components |
| Persistence | Local JSON |

## Key project files

| File | Purpose |
| --- | --- |
| `backend/src/sdr_agent.py` | Agent persona, tools, voice pipeline, and runtime entrypoint |
| `backend/src/lead_manager.py` | Lead state, summary generation, and final persistence |
| `backend/src/gan_data.py` | Local Gan.ai company and FAQ context |
| `backend/.env.example` | Backend environment template |
| `frontend/app/api/connection-details/route.ts` | Creates LiveKit room credentials for the web client |
| `frontend/app-config.ts` | Frontend branding and feature configuration |

## Getting started

### Prerequisites

- Python 3.9 or newer
- [uv](https://docs.astral.sh/uv/)
- Node.js 18 or newer and [pnpm](https://pnpm.io/)
- A local LiveKit server or a LiveKit Cloud project
- Google, Murf, and Deepgram API keys

### 1. Clone this branch

```bash
git clone --branch day-5-sdr-agent --single-branch https://github.com/Parth-Bisht-227/voice-agent-murf-falcon-10-day-challenge.git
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
uv run python src/sdr_agent.py download-files
```

## Run the agent

### Option A: Terminal conversation

From `backend/`:

```bash
uv run python src/sdr_agent.py console
```

Console mode is the quickest way to try the agent and does not require the web frontend.

### Option B: Web voice interface

For a fully local setup, start the following in separate terminals.

Terminal 1 — LiveKit server:

```bash
livekit-server --dev
```

Terminal 2 — SDR agent:

```bash
cd backend
uv run python src/sdr_agent.py dev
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

## Example prompts

- “We're exploring personalized onboarding videos for our customers.”
- “How is Gan.ai different from other personalized video platforms?”
- “Does Gan.ai offer a trial?”
- “My team has twelve people and we hope to start next month.”
- “That's everything—please summarize the details.”

## Data and demo scope

This project is a challenge demo. Lead information stays on the machine running the backend and is written to `backend/leads_db.json` only when the call is finalized. It does not connect to a production CRM, send follow-up emails, or perform external lead enrichment.

Avoid entering sensitive personal information when testing a public deployment.

## License

This project is available under the [MIT License](LICENSE). The backend and frontend are based on MIT-licensed LiveKit starter projects.

---

Built by [Parth Bisht](https://github.com/Parth-Bisht-227) for the Murf AI Voice Agents Challenge.
