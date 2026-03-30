class Player:
    def __init__(self, name):
        self.name = name
        self.score = 0
        self.level = 1

    def add_score(self, points):
        self.score += points
        print(f"{points} ochko qo'shildi.")

        if self.score >= 100:
            self.level_up()

    def level_up(self):
        self.level += 1
        self.score = 0
        print(f"{self.name} level {self.level} ga o'tdi!")

    def get_info(self):
        return f"{self.name} | Level: {self.level} | Score: {self.score}"


class Game:
    def __init__(self):
        self.players = []

    def add_player(self, player):
        self.players.append(player)

    def show_players(self):
        print("\nO'yinchilar:")
        for player in self.players:
            print(player.get_info())

    def find_player(self, name):
        for player in self.players:
            if player.name == name:
                return player
        return None


def run_game():
    game = Game()

    p1 = Player("Ali")
    p2 = Player("Vali")

    game.add_player(p1)
    game.add_player(p2)

    game.show_players()

    player = game.find_player("Ali")

    if player:
        player.add_score(50)
        player.add_score(60)

    game.show_players()


run_game()
