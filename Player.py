import random

from item import Item


class Player:

    def __init__(self, name):
        self.name = name
        self.hp = 100
        self.max_hp = 100
        self.level = 1
        self.attack = 10
        self.exp = 0
        self.gold = 0
        self.inventory = [
            Item("bandaz", 15),
            Item("apteczka", 30),
            Item("Mikstura", 50)
        ]

    def __str__(self):
        return f"{self.name} | HP: {self.hp}/{self.max_hp} | LVL: {self.level} | ATK: {self.attack}, EXP: {self.exp} | Gold: {self.gold}"

    def attack_enemy(self, enemy):
        damage = random.randint(self.attack - 3, self.attack + 3)
        enemy.hp -= damage

        print(f"{self.name} zadaje {damage} obrażen przeciwnikowi {enemy.name}")
        if enemy.hp > 0:
            print(f" {enemy.name} zostalo {enemy.hp}HP ")

    def gain_exp(self, amount):
        self.exp += amount
        print(f"+{amount} exp")
        while self.exp >= self.level * 20:
            self.level += 1
            self.max_hp += 5
            self.attack += 5
            self.hp = self.max_hp
            print(f" level up, osiagnoles level {self.level}")

    def regen_hp(self, amount):
        self.hp += amount

        if self.hp > self.max_hp:
            self.hp = self.max_hp
        print(f"+{amount} hp")

    def use_item(self):
        if not self.inventory:
            print(f"Ekwipunek jest pusty")
            return
        for i, item in enumerate(self.inventory):
            print(f"{i + 1}. {item.name}")

        try:
            choice = int(input("Wybierz Item: ")) - 1
        except ValueError:
            print("Bledny wybor")
            return
        if 0 <= choice < len(self.inventory):
            item = self.inventory.pop(choice)
            item.use(self)
