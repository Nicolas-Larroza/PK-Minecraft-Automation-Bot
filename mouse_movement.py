import minescript, math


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

look_at(x,y,z)