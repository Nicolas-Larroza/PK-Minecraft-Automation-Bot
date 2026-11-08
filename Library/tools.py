import time, subprocess, os, random, minescript #type: ignore
from .game_variables import first_chest_slot_coordinates_double, first_chest_slot_coordinates_single, slot_offset

def get_window_id():
    window_id = subprocess.run(["xdotool", "search", "--name", "Minecraft"], capture_output=True)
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

def is_double_chest():
    container =minescript.container_get_items()
    if container != None:
        time.sleep(0.3)
        print([item.slot for item in container])
        max_slot = max([item.slot for item in container])
    if max_slot > 62:
        return True
    else:
        return False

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



def click_on_item(item_to_click):
    window_id = get_window_id()
    time.sleep(0.3)
    coords = get_slot_coordinates(item_to_click.slot)
    move_mouse_to_location(window_id, coords[0], coords[1])
    time.sleep(random.uniform(0.30,1))
    click(window_id)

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