# agents/minimax_agent.py

from agents.agent import Agent
from games import game


class MinimaxAgent(Agent):

    def __init__(self):
        self.cache = {}
        self.cache_hits = 0

    def get_cache_key(self, game):

        state = game.get_state()

        return tuple(state.tolist())

    def choose_action(self, game):

        maximizing = (
            game.get_current_player() == 1
        )

        best_action = None

        if maximizing:
            best_score = float("-inf")
        else:
            best_score = float("inf")

        for action in game.get_valid_actions():

            clone = game.clone()
            clone.apply_action(action)

            score = self.minimax(
                clone,
                not maximizing
            )

            if maximizing:

                if score > best_score:
                    best_score = score
                    best_action = action

            else:

                if score < best_score:
                    best_score = score
                    best_action = action

        return best_action

    def minimax(
        self,
        game,
        maximizing
    ):
        key = self.get_cache_key(game)

        if key in self.cache:
            self.cache_hits += 1
            return self.cache[key]

        if game.is_over():
            score = self.evaluate(game)
            self.cache[key] = score

            return score

        if maximizing:

            best_score = float("-inf")

            for action in game.get_valid_actions():

                clone = game.clone()

                clone.apply_action(action)

                score = self.minimax(
                    clone,
                    False
                )

                best_score = max(
                    best_score,
                    score
                )
            self.cache[key] = best_score
            return best_score

        else:

            best_score = float("inf")

            for action in game.get_valid_actions():

                clone = game.clone()

                clone.apply_action(action)

                score = self.minimax(
                    clone,
                    True
                )

                best_score = min(
                    best_score,
                    score
                )
            self.cache[key] = best_score
            return best_score

    def evaluate(self, game):

        winner = game.get_winner()

        if winner == 1:
            return 1

        if winner == -1:
            return -1

        return 0

    def identify(self):
        return "Minimax Agent"