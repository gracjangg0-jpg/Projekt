class Item:
    def __init__(self, name, heal_value):
        self.name = name
        self.heal_value = heal_value
    def use(self, player):
        player.hp += self.heal_value
        if player.hp > player.max_hp:
            player.hp = player.max_hp
        print(f" użyto {self.name} i przywrocono {self.heal_value}HP")