# games/tictactoe.py

import numpy as np
import copy

from games.game import Game


class TicTacToe(Game):

    def __init__(self):
        self.reset()

    def reset(self):

        self.board = np.zeros((3, 3), dtype=int)

        self.current_player = 1


    def get_state(self):

        board_state = self.board.flatten()

        return np.append(
            board_state,
            self.current_player
        )

    def get_valid_actions(self):

        actions = []

        for i in range(9):

            row = i // 3
            col = i % 3

            if self.board[row][col] == 0:
                actions.append(i)

        return actions

    def apply_action(self, action):
        if isinstance(action, bool) or not isinstance(action, (int, np.integer)):
            raise ValueError("Movimiento ilegal")

        if action < 0 or action >= 9:
            raise ValueError("Movimiento ilegal")

        if self.is_over():
            raise ValueError("La partida ha terminado")

        row = action // 3
        col = action % 3

        if self.board[row][col] != 0:
            raise ValueError("Movimiento ilegal")

        self.board[row][col] = self.current_player

        self.current_player *= -1


    def _check_winner(self):
        for row in self.board:
            s = np.sum(row)
            if s == 3:
                return 1
            if s == -3:
                return -1

        for col in range(3):
            s = np.sum(self.board[:, col])
            if s == 3:
                return 1
            if s == -3:
                return -1

        main_diagonal = np.sum(np.diag(self.board))
        if main_diagonal == 3:
            return 1
        if main_diagonal == -3:
            return -1

        anti_diagonal = np.sum(np.diag(np.fliplr(self.board)))
        if anti_diagonal == 3:
            return 1
        if anti_diagonal == -3:
            return -1

        return 0

    def get_winner(self):
        return self._check_winner()

    def is_over(self):

        if self._check_winner() != 0:
            return True

        if len(self.get_valid_actions()) == 0:
            return True

        return False
    
    def render(self):

        symbols = {
            1: "X",
           -1: "O",
            0: "-"
        }

        print()

        for row in self.board:

            print(
                " ".join(
                    symbols[cell]
                    for cell in row
                )
            )

        print()

    def get_current_player(self):
        """
        Devuelve el jugador actual
        """
        return self.current_player
 
    def clone(self):
        """
        Devuelve una copia del juego
        """
        return copy.deepcopy(self)

    def state_size(self):
        """
        Devuelve el tamaño del estado
        """
        return 10

    def action_size(self):
        """
        Devuelve el tamaño de las acciones
        """
        return 9

    def declare_winner(self, winner):
        if winner == 1:
            print("Jugador X gana")
        elif winner == -1:
            print("Jugador O gana")
        else:
            print("Empate")