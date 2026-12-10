# games/game.py

from abc import ABC, abstractmethod


class Game(ABC):

    @abstractmethod
    def reset(self):
        """
        Reinicia la partida
        """
        pass

    @abstractmethod
    def get_state(self):
        """
        Devuelve el estado actual del juego
        """
        pass

    @abstractmethod
    def get_valid_actions(self):
        """
        Devuelve las acciones legales
        """
        pass

    @abstractmethod
    def apply_action(self, action):
        """
        Ejecuta una acción
        """
        pass

    @abstractmethod
    def is_terminal(self):
        """
        Indica si la partida ha terminado
        """
        pass

    @abstractmethod
    def get_winner(self):
        """
        Devuelve:
            1  -> jugador 1
           -1  -> jugador 2
            0  -> nadie
        """
        pass

    @abstractmethod
    def get_current_player(self):
        """
        Devuelve el jugador actual
        """
        pass    

    @abstractmethod
    def clone(self):
        """
        Devuelve una copia del juego
        """
        pass

    @abstractmethod
    def state_size(self):
        """
        Devuelve el tamaño del estado
        """
        pass

    @abstractmethod
    def action_size(self):
        """
        Devuelve el tamaño de las acciones
        """
        pass