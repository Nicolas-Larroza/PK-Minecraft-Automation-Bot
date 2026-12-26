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
#TODO: use modulo instead to make function better or smth
def get_orientation_inside_range(current_yaw):
    while abs(current_yaw) > 360:
        if current_yaw < 0:
            current_yaw += 360
        elif current_yaw > 0:
            current_yaw -= 360
        
    return current_yaw

def get_direction(source, dest):
    if (dest - source) % 360 < 180:
        # clockwise
        return
    else:
        return
        # anti-clockwise
        

#TODO: Fix.
#HAHAHAHHAHA
#well actually, I'll help you heheheh
#you need to fix the fact it's so damn slow. when the target is very far away, you speed up. say 1 movement per tick
def look_at(coordinates):
    print("starting to look at")
    x,y,z = coordinates
    x += 0.5
    y += 0.5
    z += 0.5
    target_yaw, target_pitch = coords_to_yaw_and_pitch(x,y,z)
    
    movement_per_tick = 0.4

    current_yaw, current_pitch = minescript.player_orientation()
    while True:
        reached_target_yaw = False
        reached_target_pitch = False
        target_range = 1
        #TODO: this breaks because, you know, fucking circles. you can't just substract or add like that.
        #you need to know the direction first and use that. refer to the get_direction function above and your
        #yaw_movement and pitch_movement below
        if current_pitch > target_pitch - target_range and current_pitch < target_pitch + target_range:
            reached_target_pitch = True
        if current_yaw > target_yaw - target_range and current_yaw < target_yaw + target_range:
            reached_target_pitch = True
        if reached_target_pitch or reached_target_yaw:
            break
        ####################################################################################
        distance = abs(target_yaw - current_yaw)
        if distance > 10:
            movement_per_tick = 1
        elif distance > 0.1:
            movement_per_tick = 0.6
        else:
            movement_per_tick = 0.1
        ####################################################################################
        current_yaw, current_pitch = minescript.player_orientation()
        print(current_yaw)
        print(current_pitch)
        current_yaw = get_orientation_inside_range(current_yaw)
        ####################################################################################
        #TODO: change yaw_movement logic to use get_direction logic
        if target_yaw - current_yaw > 0:
            yaw_movement = movement_per_tick
        else:
            yaw_movement = -movement_per_tick
        if target_pitch - current_pitch > 0:
            pitch_movement = movement_per_tick
        else:
            pitch_movement = -movement_per_tick
        ####################################################################################
        print(f"yaw - target_yaw = {target_yaw-current_yaw}")
        print(f"target yaw:{target_yaw}, target pitch:{target_pitch}, current yaw: {current_yaw}, current pitch: {current_pitch}")
        if int(target_yaw) != int(current_yaw):
            current_yaw += yaw_movement
            
        if int(target_pitch) != int(current_pitch):
            current_pitch += pitch_movement
        minescript.player_set_orientation(current_yaw, current_pitch)