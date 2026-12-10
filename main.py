from games.tictactoe import TicTacToe

from agents.human_agent import HumanAgent
from agents.random_agent import RandomAgent

from match import Match

game = TicTacToe()

player1 = HumanAgent()

player2 = RandomAgent()

match = Match(
    game,
    player1,
    player2
)

winner = match.play()

if winner == 1:
    print("Jugador X gana")

elif winner == -1:
    print("Jugador O gana")

else:
    print("Empate")