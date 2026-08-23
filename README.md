# Day 7: Indian Grocery Ordering Voice Agent

> Built for Day 7 of the **10-Day AI Voice Agents Challenge** by [Murf AI](https://murf.ai/), featuring Murf Falcon text-to-speech.

## Overview

This branch contains a conversational Indian grocery assistant that turns spoken shopping requests into a cart and a local order receipt. Customers can request exact products or describe a dish, review and revise their cart, and check out entirely through voice.

The bundled catalog contains **19 products priced in INR**. Product tags give the language model useful context for simple dish-based inference—for example, a request for Dal Chawal can resolve to basmati rice and toor dal.

## Features

- Real-time grocery ordering through LiveKit
- Static 19-item catalog with INR pricing
- Products grouped into staples, vegetables, dairy/breakfast, and snacks/beverages
- Tag-assisted ingredient inference for familiar Indian dishes
- Multi-item and quantity-aware cart additions
- Voice tools to add, remove, and review products
- Running cart totals in rupees
- Timestamped local JSON receipts at checkout
- Browser UI plus a terminal-only console mode

## Conversation flow

1. The customer asks for products or describes a dish they want to prepare.
2. The assistant uses catalog names and tags to choose matching items.
3. `add_items_to_cart` adds one or more products with quantities.
4. The assistant confirms what was added.
5. The customer can remove an item or ask to hear the current cart and total.
6. Saying “checkout” or “that's it” calls the checkout tool.
7. The order is written to JSON and the in-memory cart is cleared.

## Voice AI stack

| Layer | Implementation |
| --- | --- |
| Orchestration | LiveKit Agents for Python |
| Speech-to-text | Deepgram Nova-3 |
| Language model | Google Gemini 2.5 Flash |
| Text-to-speech | Murf Falcon, `en-US-matthew`, Conversation style |
| Voice activity detection | Silero VAD |
| Turn detection | LiveKit multilingual turn detector |
| Noise cancellation | LiveKit BVC |
| Web client | Next.js 15, React 19, LiveKit Components |
| Catalog and receipts | Local JSON |
| Observability | LiveKit metrics and usage collection |

## Key project files

| File | Purpose |
| --- | --- |
| `backend/src/grocery_agent.py` | Assistant instructions, function tools, voice pipeline, and runtime entrypoint |
| `backend/src/grocery_manager.py` | Catalog lookup, cart state, totals, and checkout persistence |
| `backend/src/catalog.json` | Product names, prices, categories, and dish-related tags |
| `backend/orders/` | Local JSON receipts and included example orders |
| `backend/.env.example` | Backend environment template |
| `frontend/app/api/connection-details/route.ts` | Creates LiveKit room credentials for the web client |

## Getting started

### Prerequisites

- Python 3.9 or newer
- [uv](https://docs.astral.sh/uv/)
- Node.js 18 or newer and [pnpm](https://pnpm.io/)
- A local LiveKit server or a LiveKit Cloud project
- Google, Murf, and Deepgram API keys

### 1. Clone this branch

```bash
git clone --branch day-7-food-grocery-ordering-voice-agent --single-branch https://github.com/Parth-Bisht-227/voice-agent-murf-falcon-10-day-challenge.git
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
uv run python src/grocery_agent.py download-files
```

## Run the agent

### Option A: Terminal conversation

From `backend/`:

```bash
uv run python src/grocery_agent.py console
```

Console mode is the quickest way to place a sample order without the web frontend.

### Option B: Web voice interface

For a fully local setup, start the following in separate terminals.

Terminal 1 — LiveKit server:

```bash
livekit-server --dev
```

Terminal 2 — grocery agent:

```bash
cd backend
uv run python src/grocery_agent.py dev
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

- “I want to make Dal Chawal. Add the ingredients from your catalog.”
- “Add four Maggi noodles and one Paneer.”
- “What's currently in my cart?”
- “Remove the Paneer.”
- “That's it, please check out.”

## Orders and demo scope

Checkout creates `backend/orders/grocery_order_<timestamp>.json`. Each receipt records an order ID, timestamp, items, quantities, unit prices, total price, INR currency, and a `placed` status. The cart is then reset for another conversation.

The catalog and prices are static demo data. This project does not connect to store inventory, customer accounts, delivery services, or a payment processor, and checkout does not charge a customer.

## License

This project is available under the [MIT License](LICENSE). The backend and frontend are based on MIT-licensed LiveKit starter projects.

---

Built by [Parth Bisht](https://github.com/Parth-Bisht-227) for the Murf AI Voice Agents Challenge.
