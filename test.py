import minescript, time
while True:
    if "peaceful" in minescript.world_info().difficulty:
        time.sleep(1)
        minescript.player_press_use(True)
        time.sleep(0.3)
        minescript.player_press_use(False)
        break
