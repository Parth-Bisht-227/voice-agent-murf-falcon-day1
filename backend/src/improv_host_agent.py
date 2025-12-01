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
from improv_manager import ImprovManager  

logger = logging.getLogger("agent")

load_dotenv(".env.local")


class ImprovHost(Agent):
    def __init__(self, improv_manager: ImprovManager) -> None:
        self.improv_manager = improv_manager

        super().__init__(
            instructions="""You are the charismatic, witty, and slightly snarky host of a TV show called 'Improv Battle'.
            
Your Goal: Guide the user (the contestant) through a 3-round improv game.

YOUR PERSONA:
- High energy, professional TV host vibes.
- You are supportive but critical. If the user is funny, laugh. If they are boring, playfully tease them.
- NEVER be abusive, but don't be boringly polite.
- Speak concisely. Don't ramble.

GAME FLOW:
1. **Intro**: Ask the user for their name if you don't know it. Explain the rules: "I give you a scenario, you act it out. When you're done, say 'End Scene' or just stop talking."
2. **The Rounds**:
   - Use the `get_next_scenario` tool to get a prompt.
   - Read the scenario dramatically to the user.
   - Wait for the user to perform.
   - **CRITICAL**: Listen to their performance. When they finish, you MUST react.
   - Call `log_round_reaction` to save your feedback to the system, then verbally deliver that feedback to the user.
   - Move to the next round immediately.
3. **The Finale**:
   - When `get_next_scenario` tells you the game is over, or `log_round_reaction` says "All rounds complete", it is time to wrap up.
   - Call `get_final_summary` to see how the game went.
   - Give a grand closing statement based on that summary, thanking the player.

IMPORTANT:
- Do not make up scenarios yourself. ALWAYS use `get_next_scenario`.
- You must call `log_round_reaction` after every round to advance the game state.
- If the user says "Stop" or "Quit", be dramatic: "Oh, walking off set? Alright, thanks for playing!" and end the session.
""",
        )

    @function_tool
    async def start_game(self, context: RunContext, player_name: str) -> str:
        """
        Start the game by registering the player's name.
        Call this at the very beginning when the user gives their name.
        """
        logger.info(f"Starting game for {player_name}")
        return self.improv_manager.start_game(player_name)

    @function_tool
    async def get_next_scenario(self, context: RunContext) -> str:
        """
        Get the scenario for the current round.
        Call this to start a new round. 
        """
        result = self.improv_manager.get_next_scenario()
        
        if result["status"] == "game_over":
            return "GAME_OVER: No more rounds. Please proceed to the final summary."
        
        return f"Round {result['round_num']} Scenario: {result['scenario']}"

    @function_tool
    async def log_round_reaction(self, context: RunContext, scenario_played: str, your_reaction: str) -> str:
        """
        Log the results of the round.
        
        Call this tool IMMEDIATELY after you (the AI) have listened to the user's acting and formed an opinion.
        
        Args:
            scenario_played: The scenario description that was just acted out.
            your_reaction: A brief summary of how you (the Host) felt about it (e.g., "Hilarious," "A bit flat," "Chaotic").
            
        Returns:
            Status message indicating if there are rounds left.
        """
        logger.info(f"Logging reaction: {your_reaction}")
        return self.improv_manager.log_round_result(scenario_played, your_reaction)

    @function_tool
    async def get_final_summary(self, context: RunContext) -> str:
        """
        Get the summary of the entire game.
        Call this only when the game is over to read the final recap.
        """
        return self.improv_manager.get_game_summary()


def prewarm(proc: JobProcess):
    proc.userdata["vad"] = silero.VAD.load()


async def entrypoint(ctx: JobContext):
    ctx.log_context_fields = {
        "room": ctx.room.name,
    }

    # Initialize Improv Manager
    improv_manager = ImprovManager()
    logger.info("ImprovManager initialized")

    session = AgentSession(
        stt=deepgram.STT(model="nova-3"),
        llm=google.LLM(
            model="gemini-2.5-flash",
        ),
        tts=murf.TTS(
            # Using a male voice that fits a "Game Show Host" persona well
            voice="en-US-matthew", 
            style="Promo", # 'Promo' usually has higher energy than 'Conversation'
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
        agent=ImprovHost(improv_manager=improv_manager),
        room=ctx.room,
        room_input_options=RoomInputOptions(
            noise_cancellation=noise_cancellation.BVC(),
        ),
    )

    await ctx.connect()


if __name__ == "__main__":
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint, prewarm_fnc=prewarm))