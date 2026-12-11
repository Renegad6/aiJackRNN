# test_load_model.py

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

print("Modelo cargado correctamente")