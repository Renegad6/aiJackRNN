# match.py

class Match:

    def __init__(
        self,
        game,
        player1,
        player2
    ):
        self.game = game
        self.player1 = player1
        self.player2 = player2

    def play(self,render=False):
        self.game.reset()

        while not self.game.is_over():
            current_player = (
                self.player1
                if self.game.current_player == 1
                else self.player2
            )

            action = current_player.choose_action(self.game)

            self.game.apply_action(action)
            if render:
                self.game.render()

        return self.game.get_winner()   

