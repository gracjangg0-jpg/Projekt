import os
import random

from Enemy import Enemy

from Player import Player


class Game:
    def __init__(self):
        player_name = str(input(f"Podaj swoją nazwę: "))
        self.player = Player(player_name)
        self.fight_count = 0

    def spawn_enemy(self):
        self.fight_count += 1
        if self.fight_count%5 == 0:
            return Enemy("Boss smok krol", 200, 20, 100)

        enemies = [
            Enemy("Goblin", 30, 5, 10),
            Enemy("Ogr", 40, 8, 11),
            Enemy("Smok", 60, 15, 13),
            Enemy("Wiedzma", 45, 9, 15),
            Enemy("szkielet", 50, 10, 10),

        ]
        return random.choice(enemies)

    def fight(self):
        enemy = self.spawn_enemy()
        print(f"\n Pojawil się {enemy.name}")

        while enemy.hp > 0 and self.player.hp > 0:
            print("\n#####AKCJA#####")
            print(f"1 - Atak")
            print(f"2 - Statystyki")
            print(f"3 - Uzyj itemu")
            print("###############")
            choice = input(f"Wybor: ")
            if choice == "1":
                self.player.attack_enemy(enemy)
                if enemy.hp > 0:
                    enemy.attack_player(self.player)
            elif choice == "2":
                print("----------")
                print(self.player)
                print(enemy)
                print("----------")
            elif choice == "3":
                self.player.use_item()
            print("\n\n\n\n\n")
        if self.player.hp > 0:
            print(f"pokonales {enemy.name}")
            self.player.gain_exp(enemy.exp)
        else:
            print(f" GAME OVER")
    def start(self):
        while self.player.hp > 0:
            self.fight()
