# ai/neural_agent.py

import torch

from pathlib import Path

from agents.agent import Agent

from torch.utils.data import DataLoader

from tools.tictactoe_dataset_generator import (
    DatasetGenerator
)

from ai.tictactoe_dataset import (
    TicTacToeDataset
)

from ai.tictactoe_network import (
    TicTacToeNetwork
)

from ai.tictactoe_trainer import (
    TicTacToeTrainer
)

from ai.model_manager import (
    ModelManager
)


class NeuralAgent(Agent):

    MODEL_PATH = "tictactoe_model.pth"

    def __init__(
        self,
        dataSetSize=100,
        epochs=10,
        force_train=False
    ):

        self.model = TicTacToeNetwork()

        if (
            not force_train
            and Path(
                self.MODEL_PATH
            ).exists()
        ):

            print(
                "Cargando modelo..."
            )

            ModelManager.load_model(
                self.model,
                self.MODEL_PATH
            )

            print(
                "Modelo cargado"
            )

        else:

            print(
                f"Entrenando red neuronal, "
                f"DataSet Size:{dataSetSize} "
                f"epochs:{epochs}"
            )

            generator = DatasetGenerator()

            samples = (
                generator.generate_dataset(
                    dataSetSize
                )
            )

            dataset = TicTacToeDataset(
                samples
            )

            dataloader = DataLoader(
                dataset,
                batch_size=16,
                shuffle=True
            )

            trainer = TicTacToeTrainer(
                self.model
            )

            trainer.train(
                dataloader,
                epochs=epochs
            )

            ModelManager.save_model(
                self.model,
                self.MODEL_PATH
            )

            print(
                "Red neuronal entrenada"
            )

        self.model.eval()

    def choose_action(
        self,
        game
    ):

        state = torch.tensor(
            game.get_state(),
            dtype=torch.float32
        ).unsqueeze(0)

        with torch.no_grad():

            scores = self.model(
                state
            )[0]

        valid_actions = (
            game.get_valid_actions()
        )

        best_action = None
        best_score = float("-inf")

        for action in valid_actions:

            score = (
                scores[action]
                .item()
            )

            if score > best_score:

                best_score = score
                best_action = action

        return best_action

    def identify(self):

        return "Neural Agent"