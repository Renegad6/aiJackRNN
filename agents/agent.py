# agents/agent.py

from abc import ABC, abstractmethod


class Agent(ABC):

    @abstractmethod
    def choose_action(self, game):
        """
        Devuelve la acción que desea ejecutar
        """
        pass