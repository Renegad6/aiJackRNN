from agents.minimax_agent import MinimaxAgent
from games.tictactoe import TicTacToe

from agents.human_agent import HumanAgent
from agents.random_agent import RandomAgent

from match import Match



playerX = MinimaxAgent()
playerO = MinimaxAgent()

print("Jugador X:"+playerX.identify())
print("Jugador O:"+playerO.identify())

for i in range(3):
    game = TicTacToe()
    print("Iteracion: " + str(i))
    match = Match(
        game,
        playerX,
        playerO
    )

    winner = match.play()
    game.declare_winner(winner)