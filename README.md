# Day 8 — Naruto-Inspired Voice Game Master

An interactive voice adventure built for Day 8 of the **Murf Falcon 10-Day Voice AI Agent Challenge**.

This project turns a LiveKit voice session into a fast-paced survival encounter. The player enters the Forest of Death carrying the Heaven Scroll, describes each move aloud, and hears the Game Master narrate the consequences in real time.

> This is an unofficial fan-made technical demo. It is not affiliated with or endorsed by the creators or rights holders of Naruto.

## Experience

The agent plays a strict Chunin Exam proctor and keeps each exchange short, dramatic, and suitable for voice.

1. The agent opens with an ambush in the Forest of Death.
2. The player responds with a dodge, attack, Ninjutsu, Taijutsu, Genjutsu, or another creative action.
3. High-stakes actions call a real d20 tool instead of relying on an invented result.
4. Rolls from 1–8 fail or trigger a counter; rolls from 9–20 succeed.
5. The Game Master narrates the outcome and asks what the player does next.

The adventure can also be restarted during the same voice session.

## Features

- Automatic spoken opening scene after the player connects
- Concise, anime-inspired narration optimized for live conversation
- Tool-backed d20 checks with critical results on 1 and 20
- Naruto-style classification of magic, combat, and illusion actions
- In-memory state for the active adventure and latest roll
- Voice activity detection, multilingual turn detection, and preemptive replies
- LiveKit usage metrics logged when the session shuts down
- Next.js voice client with transcript, chat, camera, and screen sharing

## Voice AI Stack

| Layer | Implementation |
| --- | --- |
| Real-time orchestration | LiveKit Agents for Python |
| Speech to text | Deepgram Nova-3 |
| Language model | Google Gemini 2.5 Flash, temperature `0.8` |
| Text to speech | Murf Falcon, `en-US-miles`, `Narrative`, speed `1.1` |
| Voice activity detection | Silero VAD |
| Turn detection | LiveKit Multilingual Turn Detector |
| Audio cleanup | LiveKit BVC noise cancellation |
| Web client | Next.js 15, React 19, TypeScript, and LiveKit components |

## Agent Tools

| Tool | Purpose |
| --- | --- |
| `roll_check(skill_name)` | Rolls a d20 for an attack, dodge, or ninja skill |
| `restart_adventures()` | Resets the lightweight game state for a new run |

## Key Files

```text
backend/src/voice_game_master_agent.py  # Persona, tools, and voice worker
backend/src/story_manager.py            # Dice mechanics and session state
backend/.env.example                    # Backend environment template
frontend/                               # LiveKit Next.js voice interface
```

## Getting Started

You need Python 3.9+, [`uv`](https://docs.astral.sh/uv/), Node.js, `pnpm` 10, a local LiveKit Server or LiveKit Cloud project, and API keys for Google Gemini, Murf, and Deepgram.

### 1. Clone this branch

```bash
git clone --branch day-8-voice-game-master-agent --single-branch \
  https://github.com/Parth-Bisht-227/voice-agent-murf-falcon-10-day-challenge.git
cd voice-agent-murf-falcon-10-day-challenge
```

### 2. Configure the backend

```bash
cd backend
cp .env.example .env.local
uv sync --locked
```

On PowerShell, use `Copy-Item .env.example .env.local` instead of `cp`.

Fill in `backend/.env.local`:

```env
LIVEKIT_URL=ws://127.0.0.1:7880
LIVEKIT_API_KEY=devkey
LIVEKIT_API_SECRET=secret
GOOGLE_API_KEY=your_google_api_key
MURF_API_KEY=your_murf_api_key
DEEPGRAM_API_KEY=your_deepgram_api_key
```

Download the Silero and turn-detection model files once:

```bash
uv run python src/voice_game_master_agent.py download-files
```

### 3. Configure the frontend

From the repository root:

```bash
cd frontend
cp .env.example .env.local
pnpm install
```

For local LiveKit, give the frontend the same `ws://127.0.0.1:7880`, `devkey`, and `secret` values used by the backend.

### 4. Run locally

Start each process in its own terminal:

```bash
# Terminal 1
livekit-server --dev

# Terminal 2, from backend/
uv run python src/voice_game_master_agent.py dev

# Terminal 3, from frontend/
pnpm dev
```

Open [http://localhost:3000](http://localhost:3000), start the call, and allow microphone access.

For LiveKit Cloud, skip the local server and put the Cloud `wss://` URL, API key, and API secret in both `.env.local` files. Provider keys stay in the backend file only.

## Try Saying

- “I create three shadow clones and surround them.”
- “I dodge the kunai and run toward the tower.”
- “I use a fire-style attack on the ninja above me.”
- “Restart the adventure.”

## Demo Scope

The language model carries the evolving narrative in the current conversation. `StoryManager` provides randomness and remembers only whether an adventure is active and the latest roll; there is no database, account system, long-term save file, or deterministic campaign engine.

## License

Available under the [MIT License](./LICENSE).

---

Built by Parth Bisht for the Murf Falcon 10-Day Voice AI Agent Challenge.
