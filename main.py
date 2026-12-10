from games.tictactoe import TicTacToe

game = TicTacToe()

while not game.is_terminal():
    game.render()

    print(
        "Acciones:",
        game.get_valid_actions()
    )

    try:
        action = int(input("Movimiento: "))
        game.apply_action(action)
    except EOFError:
        print("\nEntrada finalizada.")
        break
    except (TypeError, ValueError) as error:
        print(error)

game.render()

print(
    "Ganador:",
    game.get_winner()
)