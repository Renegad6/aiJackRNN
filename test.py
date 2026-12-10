from games.tictactoe import TicTacToe
from agents.human_agent import HumanAgent

game = TicTacToe()

agent = HumanAgent()

action = agent.choose_action(game)

print(action)