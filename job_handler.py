import minescript, time, random
from Library.tools import find_text_in_item_nbt_in_container, click_on_item

def join_OPskyblock():
    time.sleep(3)
    minescript.player_press_use(True)
    time.sleep(0.1)
    minescript.player_press_use(False)
    time.sleep(3)
    container = minescript.container_get_items()
    time.sleep(1)
    item_to_click = find_text_in_item_nbt_in_container(54, container, "OpSkyBlock")
    time.sleep(2)
    click_on_item(item_to_click)

minescript.echo("Started Job Handler")

while True:
    time.sleep(3)
    #Remember, whether a 
    if "Right click the compass" in str(minescript.get_scoreboard().entries):
        join_OPskyblock()
        
    else:
        time.sleep(3)
        minescript.execute("\\pk_bot/mob_grinder")
        break
    #for now, the logic shall be something like:
    #if I'm on the hub, connect to OPskyblock
    #if I'm on Opskyblock (which for now shall just be "else:"), start job "mob_grinder"