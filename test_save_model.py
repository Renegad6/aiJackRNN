# test_save_model.py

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

generator = DatasetGenerator()

samples = generator.generate_dataset(
    1000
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

ModelManager.save_model(
    model,
    "tictactoe_model.pth"
)