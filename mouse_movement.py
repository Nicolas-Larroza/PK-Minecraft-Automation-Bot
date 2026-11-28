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

def look_at(coordinates):
    x,y,z = coordinates
    x += 0.5
    y += 0.5
    z += 0.5
    target_yaw, target_pitch = coords_to_yaw_and_pitch(x,y,z)
    current_yaw, current_pitch = minescript.player_orientation()

    if target_yaw - current_yaw > 0:
        yaw_movement = 0.3
    else:
        yaw_movement = -0.3
    if target_pitch - current_pitch > 0:
        pitch_movement = 0.3
    else:
        pitch_movement = -0.3
    
    while target_yaw != current_yaw and target_pitch != current_pitch:
        time.sleep(0.5)
        print(f"target yaw:{target_yaw}, target pitch:{target_pitch}, current yaw: {current_yaw}, current pitch: {current_pitch}")
        current_pitch += pitch_movement
        current_yaw += yaw_movement
        minescript.player_set_orientation(current_yaw, current_pitch)