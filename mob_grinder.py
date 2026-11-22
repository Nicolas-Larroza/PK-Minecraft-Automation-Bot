import minescript # type: ignore
import random,subprocess, time, os, logging
from Library.game_variables import Minecraft_information, Game_state
from Library.tools import find_text_in_item_nbt_in_container, click_on_item, close_container

logger = logging.getLogger("SimpleLogger")
logger.setLevel(logging.DEBUG)

file_handler = logging.FileHandler("app.log")
logger.addHandler(file_handler)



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

game_state = Game_state()
minecraft_information = Minecraft_information()

def killing_spawnees(game_state=game_state):
    if minescript.player_get_targeted_entity() == None:
        return
    minescript.player_press_attack(True)
    time.sleep(random.uniform(0.03,0.07))
    minescript.player_press_attack(False)
    game_state.click_counter += 1

def solve_captcha(container):
    item_to_click = find_text_in_item_nbt_in_container(27, container, "not afk and are legally grinding")
    click_on_item(item_to_click.slot)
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
        #this is to switch menus to the repairer
        for i in range(0,3):
            time.sleep(1)
            click_on_item(item_to_click.slot)
        time.sleep(1)
        item_to_click = find_text_in_item_nbt_in_container(54, minescript.container_get_items(), "Restore damaged equipment")
        click_on_item(item_to_click.slot)
        time.sleep(1)
        item_to_click = find_text_in_item_nbt_in_container(54, minescript.container_get_items(), "Weapons")
        click_on_item(item_to_click.slot)
        time.sleep(1)
        close_container()


#the unnecesary, useless boolean variables are actually quite useful, it's so I can easily turn it off
if __name__ == "__main__":
    condition = True
    print("Mob Grinder Job started")
    logger.info(f"Started grinding at \n {time.asctime()}")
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
        logger.info(f"crashed at: \n {time.asctime()}")
        print("❌ Script crashed! Check app.log for details.")
