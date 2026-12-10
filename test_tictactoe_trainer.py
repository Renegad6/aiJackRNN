# test_training.py

from torch.utils.data import DataLoader

from tools.tictactoe_dataset_generator import DatasetGenerator

from ai.tictactoe_dataset import (
    TicTacToeDataset
)

from ai.tictactoe_network import (
    TicTacToeNetwork
)

from ai.tictactoe_trainer import (
    TicTacToeTrainer
)

generator = DatasetGenerator()

samples = generator.generate_dataset(
    100
)

dataset = TicTacToeDataset(
    samples
)

dataloader = DataLoader(
    dataset,
    batch_size=16,
    shuffle=True
)

model = TicTacToeNetwork()

trainer = TicTacToeTrainer(
    model
)

trainer.train(
    dataloader,
    epochs=10
)

trainer.evaluate(
    dataloader
)