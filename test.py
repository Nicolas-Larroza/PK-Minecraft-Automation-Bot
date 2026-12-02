from minescript import echo #type:ignore
from java import JavaClass #type:ignore
import time
import minescript


while True:
    yaw, pitch = minescript.player_orientation()
    print(f"yaw: {yaw}, pitch: {pitch}")