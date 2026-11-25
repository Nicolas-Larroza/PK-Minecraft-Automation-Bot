import minescript, time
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
                    
walk_forward(3)