first_chest_slot_coordinates_single = [656, 337]
first_chest_slot_coordinates_double = [659, 282]
slot_offset = 35

class Game_state():
    def __init__(self):
        self.click_counter = 0


class Minecraft_information():
    def __init__(self):
        self.item_max_damage = {
            "diamond_sword" : 1561
            }