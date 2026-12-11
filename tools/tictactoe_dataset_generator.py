# tools/dataset_generator.py

import random

from games.tictactoe import TicTacToe
from agents.minimax_agent import MinimaxAgent


class DatasetGenerator:

    def __init__(self):

        self.game = TicTacToe()

        self.teacher = MinimaxAgent()

    def generate_sample(self):

        self.game.reset()

        random_moves = random.randint(0, 8)

        for _ in range(random_moves):

            if self.game.is_over():
                break

            action = random.choice(
                self.game.get_valid_actions()
            )

            self.game.apply_action(action)

        if self.game.is_over():
            return None

        state = self.game.get_state().copy()

        best_move = self.teacher.choose_action(
            self.game
        )

        return {
            "state": state.tolist(),
            "best_move": best_move
        }

    def generate_dataset(self, num_samples):

        dataset = []

        while len(dataset) < num_samples:

            sample = self.generate_sample()

            if sample is not None:
                dataset.append(sample)

        return dataset# tools/dataset_generator.py

import random

from games.tictactoe import TicTacToe
from agents.minimax_agent import MinimaxAgent


class DatasetGenerator:

    def __init__(self):

        self.game = TicTacToe()

        self.teacher = MinimaxAgent()

    def generate_sample(self):

        self.game.reset()

        random_moves = random.randint(
            2,
            7
        )

        for _ in range(random_moves):

            if self.game.is_over():
                break

            action = random.choice(
                self.game.get_valid_actions()
            )

            self.game.apply_action(
                action
            )

        if self.game.is_over():
            return None

        state = (
            self.game
            .get_state()
            .copy()
        )

        optimal_actions = (
            self.teacher
            .get_optimal_actions(
                self.game
            )
        )

        policy = [0.0] * 9

        probability = (
            1.0 /
            len(optimal_actions)
        )

        for action in optimal_actions:

            policy[action] = probability

        return {
            "state": state.tolist(),
            "policy": policy
        }

    def generate_dataset(
        self,
        num_samples
    ):

        dataset = []

        while len(dataset) < num_samples:

            sample = (
                self.generate_sample()
            )

            if sample is not None:

                dataset.append(
                    sample
                )

        return dataset