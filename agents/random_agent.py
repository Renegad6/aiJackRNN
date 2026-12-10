# agents/random_agent.py

import random

from agents.agent import Agent


class RandomAgent(Agent):

    def choose_action(self, game):

        valid_actions = game.get_valid_actions()

        return random.choice(valid_actions)

    def identify(self): 
        return "Random Agent"