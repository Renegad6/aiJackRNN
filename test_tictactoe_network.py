# test_network.py

import torch

from ai.tictactoe_network import TicTacToeNetwork

model = TicTacToeNetwork()

sample_state = torch.tensor(
    [
        1, 0, -1,
        0, 1, 0,
       -1, 0, 0,
        1
    ],
    dtype=torch.float32
)

output = model(sample_state)

print(output)
print(output.shape)