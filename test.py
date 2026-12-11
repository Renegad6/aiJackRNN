# test_minimax.py

from games.tictactoe import TicTacToe
from agents.minimax_agent import MinimaxAgent

game = TicTacToe()

agent = MinimaxAgent()

game.apply_action(4)

print(
    agent.get_optimal_actions(
        game
    )
)