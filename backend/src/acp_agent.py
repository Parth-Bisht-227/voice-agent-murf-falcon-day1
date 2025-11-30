import logging
from dotenv import load_dotenv
from livekit.agents import (
    Agent,
    AgentSession,
    JobContext,
    JobProcess,
    MetricsCollectedEvent,
    RoomInputOptions,
    WorkerOptions,
    cli,
    metrics,
    tokenize,
    function_tool,
    RunContext,
)
from livekit.plugins import murf, silero, google, deepgram, noise_cancellation
from livekit.plugins.turn_detector.multilingual import MultilingualModel

# Import our new Commerce Logic
from commerce import CommerceManager

logger = logging.getLogger("acp-agent")
load_dotenv(".env.local")

class Assistant(Agent):
    def __init__(self, commerce_manager: CommerceManager) -> None:
        """
        Initialize the Shopping Assistant.
        """
        self.commerce_manager = commerce_manager

        super().__init__(
            instructions="""You are a helpful Voice Shopping Assistant for an online store.
            
            YOUR GOAL:
            Help the user browse products and place orders using the Agentic Commerce Protocol (ACP).

            HOW TO HANDLE REQUESTS:
            1. BROWSING: If the user asks for products (e.g., "Show me hoodies", "anything under 500?"), use the `search_catalog` tool.
            2. SUMMARIZING: When `search_catalog` returns data, summarize it briefly. Mention the Name and Price. Don't read IDs unless asked.
            3. ORDERING: If the user wants to buy something, you MUST Identify the specific `product_id` from the context of your conversation.
               - If the user says "Buy the hoodie", look at your previous search results to find the ID for the "Developer Hoodie".
               - Call `place_order` with that ID.
            4. CONFIRMATION: After placing an order, repeat the Order ID and Total Amount returned by the tool.

            TONE:
            Professional, efficient, and polite. Keep responses short and optimized for voice.
            """,
        )

    @function_tool
    async def search_catalog(self, context: RunContext, query: str = "", category: str = "", max_price: int = 0) -> str:
        """
        Search for products in the store. 
        Args:
            query: Search text (e.g. "hoodie", "black")
            category: Category filter (e.g. "electronics", "clothing")
            max_price: Optional maximum price limit
        """
        # Handle cases where LLM passes 0 for max_price meaning "no limit"
        price_limit = max_price if max_price > 0 else None
        
        logger.info(f"Searching: query='{query}', cat='{category}', price={price_limit}")
        return self.commerce_manager.search_products(query, category, price_limit)

    @function_tool
    async def place_order(self, context: RunContext, product_id: str, quantity: int = 1) -> str:
        """
        Place an order for a specific product ID.
        Args:
            product_id: The exact ID of the product (e.g., "p_001")
            quantity: How many to buy (default 1)
        """
        logger.info(f"Placing order: id={product_id}, qty={quantity}")
        result = self.commerce_manager.create_order(product_id, quantity)
        return result["message"]

    @function_tool
    async def get_recent_order(self, context: RunContext) -> str:
        """
        Get details about the user's most recent order.
        """
        logger.info("Fetching last order")
        return self.commerce_manager.get_last_order()


def prewarm(proc: JobProcess):
    proc.userdata["vad"] = silero.VAD.load()

async def entrypoint(ctx: JobContext):
    ctx.log_context_fields = {"room": ctx.room.name}

    commerce_manager = CommerceManager()
    logger.info("CommerceManager initialized")

    session = AgentSession(
        stt=deepgram.STT(model="nova-3"),
        llm=google.LLM(
            model="gemini-2.5-flash",
        ),
        tts=murf.TTS(
            voice="en-US-matthew", 
            style="Conversation",
            tokenizer=tokenize.basic.SentenceTokenizer(min_sentence_len=2),
            text_pacing=True
        ),
        turn_detection=MultilingualModel(),
        vad=ctx.proc.userdata["vad"],
        preemptive_generation=True,
    )

    usage_collector = metrics.UsageCollector()

    @session.on("metrics_collected")
    def _on_metrics_collected(ev: MetricsCollectedEvent):
        metrics.log_metrics(ev.metrics)
        usage_collector.collect(ev.metrics)

    async def log_usage():
        summary = usage_collector.get_summary()
        logger.info(f"Usage: {summary}")

    ctx.add_shutdown_callback(log_usage)

    await session.start(
        agent=Assistant(commerce_manager=commerce_manager),
        room=ctx.room,
        room_input_options=RoomInputOptions(
            noise_cancellation=noise_cancellation.BVC(),
        ),
    )

    await ctx.connect()

if __name__ == "__main__":
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint, prewarm_fnc=prewarm))