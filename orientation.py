import minescript

while True:
    yaw, pitch = minescript.player_orientation()
    print(f"yaw: {yaw}, pitch: {pitch}")