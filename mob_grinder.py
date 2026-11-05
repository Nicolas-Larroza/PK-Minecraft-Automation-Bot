import minescript # type: ignore
import random,subprocess, time, os, logging

logger = logging.getLogger("SimpleLogger")
logger.setLevel(logging.DEBUG)

file_handler = logging.FileHandler("app.log")
logger.addHandler(file_handler)

first_chest_slot_coordinates_single = [656, 337]
first_chest_slot_coordinates_double = [659, 282]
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

class Minecraft_information():
    def __init__(self):
        self.item_max_damage = {
            "diamond_sword" : 1561
            }
minecraft_information = Minecraft_information()

def killing_spawnees(game_state=game_state):
    if minescript.player_get_targeted_entity() == None:
        return
    minescript.player_press_attack(True)
    time.sleep(random.uniform(0.03,0.07))
    minescript.player_press_attack(False)
    game_state.click_counter += 1

def is_double_chest():
    """_summary_

    it returning 0 means double chest.
    it returning 1 means single chest.
    """
    container =minescript.container_get_items()
    if container != None:
        time.sleep(0.3)
        print([item.slot for item in container])
        max_slot = max([item.slot for item in container])
    if max_slot > 62:
        return True
    else:
        return False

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
    if is_double_chest():
        first_chest_slot_coordinates = first_chest_slot_coordinates_double

    else:
        first_chest_slot_coordinates = first_chest_slot_coordinates_single
        print("chest is single chest")
    column_number = slot % 9
    row_number = slot // 9
    slot_x = first_chest_slot_coordinates[0] + (slot_offset * column_number)
    slot_y = first_chest_slot_coordinates[1] + (slot_offset * row_number)
    return slot_x, slot_y

def close_container():
    window_id = get_window_id()
    current_env = os.environ.copy()
    if "DISPLAY" not in current_env:
        current_env["DISPLAY"] = ":0"
    
    
    subprocess.run(["xdotool", "key", "--window", window_id, "Escape"], env=current_env)

def find_text_in_item_nbt_in_container(container_slot_limit, container, text_to_search):
    time.sleep(1)
    curated_items = []
    for item in container:
            if item.slot < container_slot_limit:
                curated_items.append(item)
    for item in curated_items:
        nbt = str(item.nbt)
        if text_to_search in nbt:
            item_to_click = item
            break
    return item_to_click

def click_on_item(item_to_click):
    window_id = get_window_id()
    time.sleep(0.3)
    coords = get_slot_coordinates(item_to_click.slot)
    move_mouse_to_location(window_id, coords[0], coords[1])
    time.sleep(random.uniform(0.30,1))
    click(window_id)

def solve_captcha(container):
    item_to_click = find_text_in_item_nbt_in_container(27, container, "not afk and are legally grinding")
    click_on_item(item_to_click)
    print("captcha solved successfully!")

def get_item_information(name):
    inv = minescript.player_inventory()
    # order goes: item's nbt, item's slot. should only have that.
    item_information = []
    for item in inv:
        if name in item.nbt:
            item_information += [item.nbt, item.slot]
            break
    if item_information == []:
        raise Exception("Item searched with function get_item_information could not be found.")
    return item_information

def is_item_about_to_break(name):
    item_information = get_item_information(name)
    item_nbt = item_information[0].split(",")
    item_damage = ""
    for string in item_nbt:
        if "minecraft:damage" in string:
            item_damage = string
    if item_damage == "":
        #this could also happen if for some reason you use it on an item with no durability, but yk i trust you not to do
        #something so damn stupid
        return False
    item_damage = item_damage.split(":")
    item_damage = int(item_damage[2])
    if item_damage > (0.9 * minecraft_information.item_max_damage[name]):
        return True
    else:
        return False

def repair_sword():
    if is_item_about_to_break("diamond_sword"):
        minescript.chat("/shop")
        time.sleep(1)
        item_to_click = find_text_in_item_nbt_in_container(54, minescript.container_get_items(), "Switch Menus")
        for i in range(0,3):
            click_on_item(item_to_click)
        time.sleep(1)
        item_to_click = find_text_in_item_nbt_in_container(54, minescript.container_get_items(), "Restore damaged equipment")
        click_on_item(item_to_click)
        time.sleep(1)
        item_to_click = find_text_in_item_nbt_in_container(54, minescript.container_get_items(), "Weapons")
        click_on_item(item_to_click)
        time.sleep(1)
        close_container()


#the unnecesary, useless boolean variables are actually quite useful, it's so I can easily turn it off
if __name__ == "__main__":
    condition = True
    try:
        while condition:
            container = minescript.container_get_items()
            if container != None:
                time.sleep(0.2)
                solve_captcha(container)
                time.sleep(0.3)
            killing_spawnees()
            
            time.sleep(random.uniform(0.29,0.37))

            if game_state.click_counter % 30 == 0:
                repair_sword()
            if game_state.click_counter % 70 == 0:
                logger.debug(f"this is the click counter: {game_state.click_counter}")
                print("break to fool the dumb anticheat")
                time.sleep(random.uniform(3.5, 7.2))
    except Exception as e:
        logger.exception("The script crashed due to an unhandled exception:")
        print("❌ Script crashed! Check app.log for details.")