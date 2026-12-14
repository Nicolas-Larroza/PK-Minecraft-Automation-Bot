import minescript, time
from Library.tools import click_on_item, close_container
def set_up():
    minescript.chat("#allowBreak false")
    minescript.chat("#set allowBreakAnyway iron_ore,quartz_block")

def is_inventory_full():
    inventory = minescript.player_inventory()
    full_slots = len(inventory) - 4
    if full_slots >= 36:
        return True
    else:
        return False
def sell():
    minescript.chat("#stop")
    minescript.chat("/sell")
    time.sleep(0.4)
    for number in range(0,36):
        time.sleep(0.5)
        click_on_item(number+54)
    close_container()
    time.sleep(0.3)
    #0 is for the ok button
    click_on_item(0)
def start_mining():
    minescript.chat("#mine iron_ore")
set_up()
start_mining()
while True:
    inventory_full = is_inventory_full()
    if inventory_full:
        sell()