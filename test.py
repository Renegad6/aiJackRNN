import torch
from torch.utils.data import DataLoader
import torch.nn.functional as F

from games.tictactoe import TicTacToe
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

model.eval()

game = TicTacToe()

state = torch.tensor(
    game.get_state(),
    dtype=torch.float32
).unsqueeze(0)

with torch.no_grad():

    logits = model(state)

    policy = F.softmax(
        logits,
        dim=1
    )

print(policy[0])