import minescript, math
import time

#where p stands for player
px,py,pz = minescript.player_position()
x,y,z = 20,3,20

def coords_to_yaw_and_pitch(target_x,target_y,target_z):
    px,py,pz = minescript.player_position()
    eye_y = 1.62 + py
    dx = target_x - px
    dy = target_y - eye_y
    dz = target_z - pz
    yaw = -math.degrees(math.atan2(dx, dz))

    horizontal_dist = math.hypot(dx,dz)

    pitch = -math.degrees(math.atan2(dy, horizontal_dist))
    
    return yaw, pitch
#TODO: Fix.
#HAHAHAHHAHA
#well actually, I'll help you heheheh
#you need to fix the fact it's so damn slow. when the target is very far away, you speed up. say 1 movement per tick
def look_at(coordinates):
    x,y,z = coordinates
    x += 0.5
    y += 0.5
    z += 0.5
    target_yaw, target_pitch = coords_to_yaw_and_pitch(x,y,z)
    movement_per_tick = 0.4
    current_yaw, current_pitch = minescript.player_orientation()
    while int(target_yaw) != int(current_yaw) or int(target_pitch) != int(current_pitch):
        current_yaw, current_pitch = minescript.player_orientation()
        if target_yaw - current_yaw > 0:
            yaw_movement = movement_per_tick
        else:
            yaw_movement = -movement_per_tick
        if target_pitch - current_pitch > 0:
            pitch_movement = movement_per_tick
        else:
            pitch_movement = -movement_per_tick
        print(f"target yaw:{target_yaw}, target pitch:{target_pitch}, current yaw: {current_yaw}, current pitch: {current_pitch}")
        current_pitch += pitch_movement
        current_yaw += yaw_movement
        minescript.player_set_orientation(current_yaw, current_pitch)