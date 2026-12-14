import minescript, time
from Library.logger import info_log, logger
from Library.tools import end_self
import math
from legacy_implementation.mouse_movement import coords_to_yaw_and_pitch, look_at
#hi
#goal #1: move forward x blocks.
#how I could do it:
#get player position
def turn_flouts_into_integers(number_list):
    integer_list = []
    for number in number_list:
        integer_list.append(int(number))
    return integer_list

def position():
    return minescript.player_position()

def  walk_forward(blocks):
    print(f"here em blocks {blocks}")
    starting_position = position()
    while True:
        current_position = position()
        minescript.player_press_forward(True)
        for index in range(0,3):
            blocks_moved = starting_position[index] - current_position[index]
            if abs(blocks_moved) >= blocks:
                minescript.player_press_forward(False)
                print("we got there!")
                return

def block_region_magic(block_to_search):
    player_position = position()
    min_pos = [int(player_position[0]) - 31, int(player_position[1]), int(player_position[2] - 31)]
    max_pos = [int(player_position[0]) +31, int(player_position[1]) + 10, int(player_position[2]) + 31]
    region = minescript.get_block_region(min_pos, max_pos)
    min_x, min_y, min_z = min_pos
    max_x, max_y, max_z = max_pos
    blocks_found = []
    for n in range(0,abs((max_x-min_x)+1)):
        x = min_x+n
        for n in range(0, abs((max_y-min_y)+1)):
            y = min_y + n
            for n in range(0, abs((max_z-min_z)+1)):
                z = min_z + n
                block_type = region.get_block(x,y,z)
                if block_type is None:
                    continue
                if block_to_search in block_type:
                    blocks_found.append([x,y,z])
    return blocks_found

def find_closest_block(blocks):
    px,py,pz = map(math.floor,position())
    index_of_blocks = []
    for n in range(0, len(blocks)):
        x = blocks[n][0]
        y = blocks[n][1]
        z = blocks[n][2]
        bx = x - px
        by = y - py
        bz = z - pz
        closeness_index = (abs(bx)+abs(by)+abs(bz),[x,y,z])
        index_of_blocks.append(closeness_index)
    try:
        return min(index_of_blocks)
    except ValueError:
        print("No blocks found")
        end_self()
def block_difference_with_player_position(block):
    px,py,pz = map(math.floor,position())
    x = block[0]
    y = block[1]
    z = block[2]
    bx = x - px
    by = y - py
    bz = z - pz
    return [abs(bx),abs(by),abs(bz)]

def extract_y(coordinates):
    coordinates = [coordinates[0], coordinates[2]]
    return coordinates

def is_path_diagonal(coordinates):
    non_zeros = 0
    print(coordinates)
    coordinates = extract_y(coordinates)
    print(coordinates)
    for coordinate in coordinates:
        if coordinate != 0:
            non_zeros += 1
    print(non_zeros)
    if non_zeros > 1:
        return True
    return False

def walk_towards_block(block):
    block = block_difference_with_player_position(block)
    block = extract_y(block)
    block = max(block)
    walk_forward(block - 3)
blocks = block_region_magic("iron_ore")



def break_block(block_type):
    # TODO: handle case where player looks away mid-swing (target becomes None)
    if minescript.player_get_targeted_block(max_distance = 4) is None:
        return False, "NO_BLOCK_IN_REACH"
    #block.type being a string
    minescript.player_press_attack(True)
    while True:
        targeted_block = minescript.player_get_targeted_block()
        try:
            if block_type not in targeted_block.type:
                break
        except AttributeError:
            break
    minescript.player_press_attack(False)

#turn of events:
#look at a certain region of the world and get the blocks that is being searched for
#get manhattan distance of every block, return manhattan distance of closest block AND that block's coordinates (index 1)
#starts look at
#coordinates get converted to target yaw and pitch
#get current orientation
#calculate how fast the camera should move per tick based on the distance from the current orientation
#

while True:
    blocks = block_region_magic("iron_ore")
    time.sleep(1)
    block_to_mine = find_closest_block(blocks)
    look_at(block_to_mine[1])
    walk_towards_block(block_to_mine[1])
    look_at(block_to_mine[1])
    break_block("iron_ore")