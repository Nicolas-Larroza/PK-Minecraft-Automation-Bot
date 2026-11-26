import minescript, time
from Library.logger import info_log, logger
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
    starting_position = position()
    while True:
        current_position = position()
        minescript.player_press_forward(True)
        for index in range(0,3):
            blocks_moved = starting_position[index] - current_position[index]
            print(blocks_moved)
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
    player_position = position()
    index_of_blocks = []
    for n in range(0, len(blocks)):
        x = blocks[n][0]
        y = blocks[n][1]
        z = blocks[n][2]
        bx = x - int(player_position[0])
        by = y - int(player_position[1])
        bz = z - int(player_position[2])
        closeness_index = (abs(bx)+abs(by)+abs(bz),[x,y,z])
        index_of_blocks.append(closeness_index)
    return min(index_of_blocks)

blocks = block_region_magic("iron_ore")
print(find_closest_block(blocks))
