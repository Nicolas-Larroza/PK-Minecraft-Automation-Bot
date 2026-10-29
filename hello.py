import minescript
import random,subprocess, time, os, logging

logger = logging.getLogger("SimpleLogger")
logger.setLevel(logging.DEBUG)

file_handler = logging.FileHandler("app.log")
logger.addHandler(file_handler)

first_chest_slot_coordinates = [660, 336]
slot_offset = 35

def farming():
    #the unnecesary, useless boolean variables are actually quite useful, it's so I can easily turn it off
    loop = True
    #I know I shouldn't be running the While loop here, I'm just making sure this code doesn't run
    #because I won't be using it for a bit
    while loop==True:
        minescript.player_press_right(True)
        targeted_block = minescript.player_get_targeted_block()
        if targeted_block.type == "minecraft:player_head[powered=false,rotation=4]":
            minescript.player_press_right(False)
            minescript.player_press_attack(True)
            time.sleep(1)
            minescript.player_press_attack(False)

class Game_state():
    def __init__(self):
        self.click_counter = 0
game_state = Game_state()

def killing_spawnees(game_state=game_state):
    if minescript.player_get_targeted_entity() == None:
        return
    minescript.player_get_targeted_entity()
    minescript.player_press_attack(True)
    time.sleep(random.uniform(0.03,0.07))
    minescript.player_press_attack(False)
    game_state.click_counter += 1

def get_window_id():
    window_id = subprocess.run(["xdotool", "search", "--name", "Minecraft"], capture_output=True)
    logger.debug(f"window id gotten from xdotool: {window_id.stdout.decode().strip()}")
    return window_id.stdout.decode().strip()

def move_mouse_to_location(window_id, target_x, target_y):
    current_env = os.environ.copy()

    if "DISPLAY" not in current_env:
        current_env["DISPLAY"] = ":0"

    subprocess.run(["xdotool", "mousemove", "--window", window_id, str(target_x), str(target_y)], env=current_env)

def click(window_id):
    current_env = os.environ.copy()

    if "DISPLAY" not in current_env:
        current_env["DISPLAY"] = ":0"
    subprocess.run(["xdotool", "click", "--window", window_id, "1"], env=current_env)

def get_slot_coordinates(slot):
    if slot <= 8:
        slot_y = first_chest_slot_coordinates[1]
        slot_x = first_chest_slot_coordinates[0] + slot_offset * slot
        logger.debug(f"slot coordinates (if slot <= 8): {slot_x}, {slot_y}")
        return slot_x, slot_y
    elif slot > 8 and slot < 18:
        slot_y = first_chest_slot_coordinates[1] + slot_offset
        slot_x = first_chest_slot_coordinates[0] + slot_offset * (slot - 9)
        logger.debug(f"slot coordinates (if slot > 8 < 18): {slot_x}, {slot_y}")
        return slot_x, slot_y
    elif slot >= 18:
            slot_y = first_chest_slot_coordinates[1] + slot_offset * 2
            slot_x = first_chest_slot_coordinates[0] + slot_offset * (slot - 18)
            logger.debug(f"slot coordinates (if slot >= 18): {slot_x}, {slot_y}")
            return slot_x, slot_y

def solve_captcha(container):
    logger.info("Starting to solve the captcha!")
    item_ids = []
    unique_item = []
    the_item_slot = 0
    curated_items = []
    for item in container:
        if item.slot < 27:
            item_ids.append(item.item)
            curated_items.append(item)
    logger.debug(f"this is the list of item_ids after filtering for the first 26 ones: {item_ids}")
    for item in item_ids:
        if item != item_ids[0]:
            unique_item.append(item)
            logger.debug(f"Item that was different to the first Item: {item}")
        if item != item_ids[1]:
            unique_item.append(item)
            logger.debug(f"Item that was different to the second Item: {item}")
    try:
        time.sleep(0.1)
        if unique_item[0] == unique_item[1]:
            logger.debug(f"apparently, {unique_item[0]} was the same as {unique_item[1]}")
            unique_item = unique_item[0]
        else:
            #this is a complete spaghetti fix, but if it works, then I'll just fix it later (never)
            #sorry future me.
            logger.debug("the two examples of the unique items weren't the same. this means the unique item is in slot 1.")
            unique_item = unique_item[1]
    except IndexError as a:
        print(f"Something went wrong, Probably couldn't find two things that we're different from the rest: {a}")
    for item in curated_items:
        if item.item == unique_item:
            logger.debug(f"unique item's slot number (starting at 0): {item.slot}")
            the_item_slot = int(item.slot)
    window_id = get_window_id()
    time.sleep(0.3)
    coords = get_slot_coordinates(the_item_slot)
    move_mouse_to_location(window_id, coords[0], coords[1])
    time.sleep(random.uniform(1.41,2.53))
    click(window_id)
    print("captcha solved successfully!")

#the unnecesary, useless boolean variables are actually quite useful, it's so I can easily turn it off
condition = True
while condition:
    container = minescript.container_get_items()

    if container != None:
        solve_captcha(container)
    
    killing_spawnees()
    
    time.sleep(random.uniform(0.29,0.37))

    if game_state.click_counter % 70 == 0:
        logger.debug(f"this is the click counter: {game_state.click_counter}")
        print("break to fool the dumb anticheat")
        time.sleep(random.uniform(3.5, 7.2))
