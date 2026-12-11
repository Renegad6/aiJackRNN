# test_loaded_policy.py

import torch
import torch.nn.functional as F

from games.tictactoe import TicTacToe

from ai.tictactoe_network import (
    TicTacToeNetwork
)

from ai.model_manager import (
    ModelManager
)

model = TicTacToeNetwork()

ModelManager.load_model(
    model,
    "tictactoe_model.pth"
)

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