from agents.random_agent import RandomAgent
from agents.neural_agent import NeuralAgent
from agents.minimax_agent import MinimaxAgent

from games.tictactoe import TicTacToe

from match import Match


NUM_GAMES = 500
DATASET_SIZE = 10000
EPOCHS = 50

playerX = MinimaxAgent()
playerO = NeuralAgent(DATASET_SIZE,EPOCHS)

print("Jugador X: " + playerX.identify())
print("Jugador O: " + playerO.identify())

x_wins = 0
o_wins = 0
draws = 0
trace=False

for i in range(NUM_GAMES):

    game = TicTacToe()

    if(not i%10):
        print(f"Iteracion: {i + 1}")

    match = Match(
        game,
        playerX,
        playerO
    )

    winner = match.play(trace)

    if(trace):
        game.declare_winner(winner)

    if winner == 1:
        x_wins += 1

    elif winner == -1:
        o_wins += 1

    else:
        draws += 1

print()
print("===================================")
print("RESULTADOS DEL TORNEO")
print("===================================")
print(f"Partidas: {NUM_GAMES}")
print(f"Victorias X ({playerX.identify()}): {x_wins}")
print(f"Victorias O ({playerO.identify()}): {o_wins}")
print(f"Empates: {draws}")
print()

print("Porcentajes:")
print(f"X:       {100 * x_wins / NUM_GAMES:.2f}%")
print(f"O:       {100 * o_wins / NUM_GAMES:.2f}%")
print(f"Empates: {100 * draws / NUM_GAMES:.2f}%")