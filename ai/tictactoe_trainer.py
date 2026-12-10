# ai/tictactoe_trainer.py

import torch
import torch.nn as nn
import torch.optim as optim


class TicTacToeTrainer:

    def __init__(
        self,
        model,
        learning_rate=0.001
    ):

        self.model = model

        self.criterion = nn.CrossEntropyLoss()

        self.optimizer = optim.Adam(
            self.model.parameters(),
            lr=learning_rate
        )

    def train(
        self,
        dataloader,
        epochs
    ):

        self.model.train()

        for epoch in range(epochs):

            total_loss = 0.0
            total_samples = 0
            correct_predictions = 0

            for states, labels in dataloader:

                self.optimizer.zero_grad()

                outputs = self.model(states)

                loss = self.criterion(
                    outputs,
                    labels
                )

                loss.backward()

                self.optimizer.step()

                total_loss += loss.item()

                predictions = torch.argmax(
                    outputs,
                    dim=1
                )

                correct_predictions += (
                    predictions == labels
                ).sum().item()

                total_samples += labels.size(0)

            average_loss = (
                total_loss /
                len(dataloader)
            )

            accuracy = (
                correct_predictions /
                total_samples
            )

            print(
                f"Epoch {epoch + 1}/{epochs} "
                f"Loss={average_loss:.4f} "
                f"Accuracy={accuracy:.4f}"
            )

    def evaluate(
        self,
        dataloader
    ):

        self.model.eval()

        total_loss = 0.0
        total_samples = 0
        correct_predictions = 0

        with torch.no_grad():

            for states, labels in dataloader:

                outputs = self.model(
                    states
                )

                loss = self.criterion(
                    outputs,
                    labels
                )

                total_loss += loss.item()

                predictions = torch.argmax(
                    outputs,
                    dim=1
                )

                correct_predictions += (
                    predictions == labels
                ).sum().item()

                total_samples += labels.size(0)

        average_loss = (
            total_loss /
            len(dataloader)
        )

        accuracy = (
            correct_predictions /
            total_samples
        )

        print(
            f"Evaluation "
            f"Loss={average_loss:.4f} "
            f"Accuracy={accuracy:.4f}"
        )

        return {
            "loss": average_loss,
            "accuracy": accuracy
        }