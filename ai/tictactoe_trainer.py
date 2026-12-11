# ai/tictactoe_trainer.py

import torch
import torch.nn as nn
import torch.optim as optim
import torch.nn.functional as F


class TicTacToeTrainer:

    def __init__(
        self,
        model,
        learning_rate=0.001
    ):

        self.model = model

        self.criterion = nn.KLDivLoss(
            reduction="batchmean"
        )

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

            for states, policies in dataloader:

                self.optimizer.zero_grad()

                logits = self.model(
                    states
                )

                log_probs = F.log_softmax(
                    logits,
                    dim=1
                )

                loss = self.criterion(
                    log_probs,
                    policies
                )

                loss.backward()

                self.optimizer.step()

                total_loss += loss.item()

            average_loss = (
                total_loss /
                len(dataloader)
            )

            print(
                f"Epoch {epoch + 1}/{epochs} "
                f"Loss={average_loss:.4f}"
            )

    def evaluate(
        self,
        dataloader
    ):

        self.model.eval()

        total_loss = 0.0

        with torch.no_grad():

            for states, policies in dataloader:

                logits = self.model(
                    states
                )

                log_probs = F.log_softmax(
                    logits,
                    dim=1
                )

                loss = self.criterion(
                    log_probs,
                    policies
                )

                total_loss += loss.item()

        average_loss = (
            total_loss /
            len(dataloader)
        )

        print(
            f"Evaluation "
            f"Loss={average_loss:.4f}"
        )

        return average_loss