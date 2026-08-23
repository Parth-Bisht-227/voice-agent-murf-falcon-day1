# Day 9 — Voice Commerce Assistant

An ACP-style shopping agent built for Day 9 of the **Murf Falcon 10-Day Voice AI Agent Challenge**.

The project demonstrates a voice-first commerce flow using LiveKit function tools: a shopper can browse a small catalog, narrow products by category or price, place a local order, and ask for the latest order summary.

> This is a self-contained ACP-style demo, not an integration with an external Agentic Commerce Protocol service, storefront, payment processor, or inventory system.

## Shopping Flow

1. The shopper asks for a product, category, feature, or budget.
2. The agent calls `search_catalog` and briefly reads back matching names and prices.
3. When the shopper chooses an item, the agent identifies its internal product ID.
4. `place_order` creates an order for the requested quantity and returns its ID and total.
5. The order is appended to a local `orders.json` file for later recall.

The `get_recent_order` tool can summarize the latest order created by the demo.

## Features

- Natural-language search across product names and tags
- Category and maximum-price filters
- Five-product catalog priced in Indian rupees
- Tool-driven order creation with generated short order IDs
- Quantity, unit price, total, currency, and timestamp stored per order
- Concise responses designed for spoken interaction
- Voice activity detection, multilingual turn detection, and preemptive replies
- Next.js voice client with transcript, chat, camera, and screen sharing

## Demo Catalog

| ID | Product | Price | Category |
| --- | --- | ---: | --- |
| `p_001` | Developer Hoodie | ₹1,200 | Clothing |
| `p_002` | Mechanical Keyboard | ₹4,500 | Electronics |
| `p_003` | Ceramic Coffee Mug | ₹350 | Kitchen |
| `p_004` | AI Handbook 2025 | ₹800 | Books |
| `p_005` | Noise Cancelling Headphones | ₹15,000 | Electronics |

## Voice AI Stack

| Layer | Implementation |
| --- | --- |
| Real-time orchestration | LiveKit Agents for Python |
| Speech to text | Deepgram Nova-3 |
| Language model | Google Gemini 2.5 Flash |
| Text to speech | Murf Falcon, `en-US-matthew`, `Conversation` |
| Voice activity detection | Silero VAD |
| Turn detection | LiveKit Multilingual Turn Detector |
| Audio cleanup | LiveKit BVC noise cancellation |
| Web client | Next.js 15, React 19, TypeScript, and LiveKit components |

The agent exposes `search_catalog(query, category, max_price)`, `place_order(product_id, quantity)`, and `get_recent_order()` as LiveKit function tools.

## Key Files

```text
backend/src/acp_agent.py   # Shopping persona, tools, and voice worker
backend/src/commerce.py    # Static catalog, search, and JSON order storage
backend/orders.json        # Generated locally after the first order
frontend/                  # LiveKit Next.js voice interface
```

## Getting Started

You need Python 3.9+, [`uv`](https://docs.astral.sh/uv/), Node.js, `pnpm` 10, a local LiveKit Server or LiveKit Cloud project, and API keys for Google Gemini, Murf, and Deepgram.

### 1. Clone this branch

```bash
git clone --branch day-9-ecommerce-acp-agent --single-branch \
  https://github.com/Parth-Bisht-227/voice-agent-murf-falcon-10-day-challenge.git
cd voice-agent-murf-falcon-10-day-challenge
```

### 2. Configure the backend

```bash
cd backend
cp .env.example .env.local
uv sync --locked
uv run python src/acp_agent.py download-files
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
uv run python src/acp_agent.py dev

# Terminal 3, from frontend/
pnpm dev
```

Open [http://localhost:3000](http://localhost:3000), start the call, and allow microphone access.

For LiveKit Cloud, skip the local server and put the Cloud `wss://` URL, API key, and API secret in both `.env.local` files. Provider keys stay in the backend file only.

## Try Saying

- “Show me electronics under 5,000 rupees.”
- “Do you have a black hoodie?”
- “Buy two of the mechanical keyboards.”
- “What was my most recent order?”

## Demo Scope and Data

The catalog is hard-coded and orders are stored in one local JSON file relative to the backend process. There is no authentication, payment capture, stock management, remote checkout, or user-specific order history. Delete `backend/orders.json` to clear demo orders when running with the commands above.

## License

Available under the [MIT License](./LICENSE).

---

Built by Parth Bisht for the Murf Falcon 10-Day Voice AI Agent Challenge.
