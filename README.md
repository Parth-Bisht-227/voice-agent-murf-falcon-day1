# Day 2 — Coffee Ordering Voice Agent

> A conversational barista that collects, validates, and saves a complete coffee order through natural voice interaction.

Built for the **Murf AI 10-Day Voice Agents Challenge** using Murf Falcon TTS and LiveKit Agents.

## Overview

This branch turns the challenge starter into a Cafe Coffee Day-style ordering assistant. The agent guides a customer through an order one question at a time, keeps track of the current selections, validates them against the available menu, and saves the confirmed order as JSON.

The repository contains both the Python voice-agent backend and a Next.js web client for joining the LiveKit session.

## What It Does

- Takes coffee orders through voice or typed chat.
- Collects the drink, cup size, milk preference, extras, and customer name.
- Validates selections against a fixed menu before updating the order.
- Lets the customer add or remove extras and review the current order.
- Prevents incomplete orders from being submitted.
- Writes every completed order to a timestamped JSON file.
- Resets its in-memory state so it is ready for the next customer.

## Conversation Flow

1. Welcome the customer.
2. Ask for a drink.
3. Collect the size and milk preference.
4. Add any requested extras or toppings.
5. Ask for the customer's name.
6. Read the order back, confirm it, and save it.

Try prompts such as:

- "I'd like a large oat-milk latte."
- "Add an extra shot and caramel drizzle."
- "What have you added to my order so far?"
- "Remove the caramel and place the order for Parth."

## Voice Stack

| Layer | Implementation |
| --- | --- |
| Realtime orchestration | LiveKit Agents for Python |
| Speech to text | Deepgram Nova-3 |
| Language model | Google Gemini 2.5 Flash |
| Text to speech | Murf, `en-US-matthew` in Conversation style |
| Turn handling | Silero VAD and LiveKit multilingual turn detector |
| Audio cleanup | LiveKit BVC noise cancellation |
| Web client | Next.js 15, React 19, TypeScript, and Tailwind CSS |
| Persistence | Local JSON files |

## Project Structure

```text
.
├── backend/
│   ├── src/
│   │   ├── agent.py          # Barista persona, tools, and voice pipeline
│   │   └── order_manager.py  # Menu validation, order state, and persistence
│   ├── orders/               # Example and generated order records
│   └── pyproject.toml
├── frontend/                 # LiveKit Next.js voice-agent client
└── start_app.sh              # Convenience launcher for local development
```

## Getting Started

### Prerequisites

- Python 3.9 or newer
- [`uv`](https://docs.astral.sh/uv/)
- Node.js 18 or newer and `pnpm`
- A LiveKit Cloud project or a local LiveKit server
- Google, Murf, and Deepgram API keys

### 1. Clone This Branch

```bash
git clone --branch main --single-branch https://github.com/Parth-Bisht-227/voice-agent-murf-falcon-10-day-challenge.git
cd voice-agent-murf-falcon-10-day-challenge
```

### 2. Configure the Environment

Create the backend environment file:

```bash
cp backend/.env.example backend/.env.local
```

Fill in:

| Variable | Used for |
| --- | --- |
| `LIVEKIT_URL` | LiveKit server or Cloud WebSocket URL |
| `LIVEKIT_API_KEY` | LiveKit project authentication |
| `LIVEKIT_API_SECRET` | LiveKit project authentication |
| `GOOGLE_API_KEY` | Gemini LLM |
| `MURF_API_KEY` | Murf speech synthesis |
| `DEEPGRAM_API_KEY` | Deepgram speech recognition |

Create `frontend/.env.local` from `frontend/.env.example` and set the same three LiveKit values:

```bash
cp frontend/.env.example frontend/.env.local
```

For local development, the included examples use `ws://127.0.0.1:7880`, `devkey`, and `secret`. When using LiveKit Cloud, use the project's `wss://` URL and credentials instead.

### 3. Install Dependencies and Models

```bash
cd backend
uv sync
uv run python src/agent.py download-files

cd ../frontend
pnpm install
cd ..
```

### 4. Run the App

Start each service in its own terminal:

```bash
# Terminal 1 — omit this when using LiveKit Cloud
livekit-server --dev
```

```bash
# Terminal 2
cd backend
uv run python src/agent.py dev
```

```bash
# Terminal 3
cd frontend
pnpm dev
```

Open [http://localhost:3000](http://localhost:3000) and start a call. To talk to the backend directly without the web client, run `uv run python src/agent.py console` from `backend/`.

## Order Output

Completed orders are stored under `backend/orders/` when the backend is launched from that directory. Each record includes an order ID, timestamp, customer name, selections, and completion status. This challenge build uses local files rather than a database, payment flow, or production ordering API.

## License

This project builds on the MIT-licensed LiveKit starter projects. See [LICENSE](./LICENSE) for details.

---

Built by [Parth Bisht](https://github.com/Parth-Bisht-227) for the [Murf AI Voice Agents Challenge](https://murf.ai/).
