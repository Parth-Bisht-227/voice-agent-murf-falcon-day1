import logging
import random
from dataclasses import dataclass, field
from typing import Optional, List, Dict

logger = logging.getLogger("improv_manager")

@dataclass
class ImprovState:
    """
    Tracks the state of the current game session.
    """
    player_name: Optional[str] = None
    current_round: int = 0
    max_rounds: int = 3
    # Stores history: [{"scenario": str, "host_reaction": str}]
    round_history: List[Dict[str, str]] = field(default_factory=list)
    is_game_active: bool = False

class ImprovManager:
    """
    Manages the flow of the Improv Battle game.
    """

    def __init__(self):
        self.state = ImprovState()
        
        # Pre-defined scenarios to pick from
        self.scenarios = [
            "You are a barista who has to tell a customer that their latte is actually a portal to another dimension.",
            "You are a time-travelling tour guide explaining modern smartphones to someone from the 1800s.",
            "You are a cat trying to convince your owner that you did NOT knock over the vase, despite being covered in flowers.",
            "You are a super-villain giving a monologue, but you keep getting interrupted by a telemarketer call.",
            "You are a restaurant waiter who must calmly tell a customer that their order has escaped the kitchen.",
            "You are an alien trying to order a pizza using only knowledge gained from watching 90s sitcoms.",
            "You are a ghost trying to haunt a house, but the new owners are really into it and keep giving you positive feedback."
        ]
        # Shuffle scenarios so every game is different
        random.shuffle(self.scenarios)

    def start_game(self, player_name: str) -> str:
        """Initialize the game state."""
        self.state.player_name = player_name
        self.state.is_game_active = True
        self.state.current_round = 0
        self.state.round_history = []
        logger.info(f"Game started for {player_name}")
        return f"Welcome, {player_name}! Let's get this Improv Battle started!"

    def get_next_scenario(self) -> Dict:
        """
        Retrieves a scenario for the next round.
        Returns a dict indicating if the game can continue or if it's over.
        """
        if self.state.current_round >= self.state.max_rounds:
            return {"status": "game_over", "message": "That was the final round!"}

        if not self.scenarios:
            # Fallback if we run out of scenarios (unlikely in short game)
            scenario = "You are an improv student who forgot the prompt."
        else:
            scenario = self.scenarios.pop(0)

        self.state.current_round += 1
        
        return {
            "status": "continue",
            "round_num": self.state.current_round,
            "scenario": scenario
        }

    def log_round_result(self, scenario: str, host_reaction: str) -> str:
        """
        Logs the result of a round (the scenario and how the host reacted).
        """
        self.state.round_history.append({
            "scenario": scenario,
            "host_reaction": host_reaction
        })
        logger.info(f"Round {self.state.current_round} logged.")
        
        remaining = self.state.max_rounds - self.state.current_round
        if remaining == 0:
            return "All rounds complete. Time for the summary!"
        return f"Round recorded. {remaining} rounds to go."

    def get_game_summary(self) -> str:
        """
        Generates a summary of the game state for the final host monologue.
        """
        if not self.state.round_history:
            return "We didn't get through any rounds! Stage fright?"

        summary = f"Game Summary for {self.state.player_name}:\n"
        for i, round_data in enumerate(self.state.round_history, 1):
            summary += f"Round {i}: {round_data['scenario']} | Host Reaction: {round_data['host_reaction']}\n"
        
        self.state.is_game_active = False
        return summary