# test_batch.py

import torch

from ai.tictactoe_network import TicTacToeNetwork

model = TicTacToeNetwork()

batch = torch.randn(16, 10)

output = model(batch)

print(output.shape)