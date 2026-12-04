import time, subprocess, os, random, minescript #type: ignore
from .game_variables import first_chest_slot_coordinates_double, first_chest_slot_coordinates_single, slot_offset
from .logger import info_log
from java import JavaClass #type:ignore
Minecraft = JavaClass("net.minecraft.client.Minecraft")
containerInput = JavaClass("net.minecraft.world.inventory.ContainerInput")
minecraft = Minecraft.getInstance()

def click_on_item(slot):
    #the 0 after slot means left click
    minecraft.gameMode.handleContainerInput(minecraft.player.containerMenu.containerId, slot, 0, containerInput.PICKUP, minecraft.player)

def is_double_chest():
    container =minescript.container_get_items()
    if container != None:
        time.sleep(0.3)
        info_log([item.slot for item in container])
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
        info_log("chest is single chest")
    column_number = slot % 9
    row_number = slot // 9
    slot_x = first_chest_slot_coordinates[0] + (slot_offset * column_number)
    slot_y = first_chest_slot_coordinates[1] + (slot_offset * row_number)
    return slot_x, slot_y

def close_container():
    minecraft.player.closeContainer()

def   find_text_in_item_nbt_in_container(container_slot_limit, text_to_search):
    info_log("[find_text_in_item_nbt_in_container]")
    curated_items = []
    item_to_click = None
    times_searched = 0
    container = minescript.container_get_items()
    time.sleep(1)
    for item in container:
            if item.slot < container_slot_limit:
                curated_items.append(item)
    while item_to_click is None:
        times_searched += 1
        if times_searched > 5:
            info_log("I've searched more than 5 times and I have not found it yet. something has gone wrong. Ending search")
            return None
        info_log(f"starting search. times searched: {times_searched}")
        time.sleep(1)
        container = minescript.container_get_items()
        for item in curated_items:
            nbt = str(item.nbt)
            if text_to_search in nbt:
                item_to_click = item
                break
    info_log("[Exiting find_text_in_item_nbt_in_container]")
    return item_to_click

def end_self():
    job_list = minescript.job_info()
    for job in job_list:
        if job.self:
            minescript.execute(f"\\killjob {job.job_id}")