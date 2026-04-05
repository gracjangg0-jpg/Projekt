import random
class Enemy:
    def __init__(self, name, hp, attack, exp):
        self.name = name
        self.hp = hp
        self.attack = attack
        self.exp = exp
        self.max_hp = self.hp
    def __str__(self):
        return f"{self.name} | HP: {self.hp}/{self.max_hp} | ATK: {self.attack}, EXP: {self.exp}"

    def attack_player(self, player):
        damage = random.randint(self.attack - 3, self.attack + 3)
        player.hp -= damage

        print(f"{self.name} zadaje {damage} obrażen graczowi {player.name}")
        if player.hp > 0:
            print(f"{player.name} zostalo {player.hp}HP")