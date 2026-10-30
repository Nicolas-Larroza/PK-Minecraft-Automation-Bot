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
#there's 3 known captchas to me:
#1: there's a bunch of items and a unique item. you must click on that unique item to solve the captcha. the unique item's name is always in green and says confirm
#or something similar.
#2:there's a bunch of the same item and you must click on the only one that says "confirm" or "click to confirm" or something i forgot, name's also green.
#3: there's only one item, which also says confirm and it's name is green, and you must click it.
#now that I think about it, I could had just looked at all the items and looked for the one that had like, the confirm sentence in it's NBT instead of doing whatever
#I did here. OMG. sigh that's programming I guess.
def solve_captcha(container):
    curated_items = []
    for item in container:
            if item.slot < 27:
                curated_items.append(item)
    for item in curated_items:
        nbt = str(item.nbt)
        x = nbt.find("not afk and are legally grinding")
        if x != -1:
            item_to_click = item
            break
    window_id = get_window_id()
    time.sleep(0.3)
    coords = get_slot_coordinates(item_to_click.slot)
    move_mouse_to_location(window_id, coords[0], coords[1])
    time.sleep(random.uniform(1.41,2.53))
    click(window_id)
    print("captcha solved successfully!")
    logger.debug(str(curated_items))



#the unnecesary, useless boolean variables are actually quite useful, it's so I can easily turn it off
condition = True
while condition:
    container = minescript.container_get_items()

    if container != None:
        time.sleep(0.2)
        solve_captcha(container)
    
    killing_spawnees()
    
    time.sleep(random.uniform(0.29,0.37))

    if game_state.click_counter % 70 == 0:
        logger.debug(f"this is the click counter: {game_state.click_counter}")
        print("break to fool the dumb anticheat")
        time.sleep(random.uniform(3.5, 7.2))
