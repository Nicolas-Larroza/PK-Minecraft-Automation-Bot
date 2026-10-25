import minescript
import time
import random
#useful functions for my purposes
#player_position
#player_hand_items
#player_inventory
#press_key_bind

#REALLY USEFUL, however all of these can also be done with press_key_bind if I so desire
#player_press_forward
#player_press_backward
#player_press_left
#player_press_right
#player_press_jump
#player_press_sprint
#player_press_sneak
#player_press_use (right click)
#player_press_attack (left click)
#player_press_swap_hands (f)
#player_press_drop
#############################
#player_orientation
#player_set_orientation
#player_get_targeted_block
#player_get_targeted_entity
#player_health
#player
#entities
#getblock (at x,y,z)
#Rotations (rotates on an axis with a certain number of degrees. sounds really useful, though for later)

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

def killing_spawnees():
    if minescript.player_get_targeted_entity() == None:
        return
    minescript.player_get_targeted_entity()
    minescript.player_press_attack(True)
    time.sleep(random.uniform(0.03,0.07))
    minescript.player_press_attack(False)

click_counter = 0

#while True:
#    container = minescript.container_get_items()
 #   print(minescript.container_get_items())
#    if container != None:
#        break

#the unnecesary, useless boolean variables are actually quite useful, it's so I can easily turn it off
condition = True
while condition:
    killing_spawnees()
    click_counter += 1
    time.sleep(random.uniform(1.2, 1.6))

    if click_counter % random.randint(30,55) == 0:
        print("break to fool the dumb anticheat")
        time.sleep(random.uniform(3.5, 7.2))
