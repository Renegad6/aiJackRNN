# agents/human_agent.py

from agents.agent import Agent
from games import game


class HumanAgent(Agent):

    def choose_action(self, game):

        while True:
            print(
                "Acciones válidas:",
                game.get_valid_actions()
            )

            try:
                action = int(
                    input("Movimiento: ")
                )

                if action in game.get_valid_actions():
                    return action

                print(
                    f"Movimiento no válido. "
                    f"Opciones: {game.get_valid_actions()}"
                )

            except ValueError:

                print(
                    "Debes introducir un número."
                )


        def identify(self):
            return "Human Agent"