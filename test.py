from minescript import echo #type:ignore
from java import JavaClass #type:ignore
import time
import minescript
from legacy_implementation.mouse_movement import look_at
from legacy_implementation.movement import block_region_magic, find_closest_block


blocks = block_region_magic("iron_ore")
time.sleep(1)
block_to_mine = find_closest_block(blocks)
look_at(block_to_mine[1])