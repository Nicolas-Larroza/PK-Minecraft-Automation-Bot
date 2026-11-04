def solve_captcha_legacy(container):
    logger.info("Starting to solve the captcha!")
    item_ids = []
    unique_item = []
    the_item_slot = 0
    curated_items = []
    for item in container:
        if item.slot < 27:
            item_ids.append(item.item)
            curated_items.append(item)
    logger.debug(f"this is the list of item_ids after filtering for the first 26 ones: {item_ids}")
    for item in item_ids:
        if item != item_ids[0]:
            unique_item.append(item)
            logger.debug(f"Item that was different to the first Item: {item}")
        if item != item_ids[1]:
            unique_item.append(item)
            logger.debug(f"Item that was different to the second Item: {item}")
    logger.debug(f"unique item list: {unique_item}")
    try:
        time.sleep(0.1)
        if unique_item[0] == unique_item[1]:
            logger.debug(f"apparently, {unique_item[0]} was the same as {unique_item[1]}")
            unique_item = unique_item[0]
        else:
            #this is a complete spaghetti fix, but if it works, then I'll just fix it later (never)
            #sorry future me.
            logger.debug("the two examples of the unique items weren't the same. this means the unique item is in slot 1.")
            unique_item = unique_item[1]
    except IndexError as a:
        logger.debug("Could not find a unique item, the system will assume this is the other type of captcha.")
        logger.debug(curated_items)
        return
    for item in curated_items:
        if item.item == unique_item:
            logger.debug(f"unique item's slot number (starting at 0): {item.slot}")
            the_item_slot = int(item.slot)
    window_id = get_window_id()
    time.sleep(0.3)
    coords = get_slot_coordinates(the_item_slot)
    move_mouse_to_location(window_id, coords[0], coords[1])
    time.sleep(random.uniform(1.41,2.53))
    click(window_id)
    print("captcha solved successfully!")

def get_slot_coordinates_legacy(slot):
    if slot <= 8:
        slot_y = first_chest_slot_coordinates[1]
        slot_x = first_chest_slot_coordinates[0] + slot_offset * slot
        logger.debug(f"slot coordinates (if slot <= 8): {slot_x}, {slot_y}")
        return slot_x, slot_y
    elif slot > 8 and slot < 18:
        slot_y = first_chest_slot_coordinates[1] + slot_offset
        slot_x = first_chest_slot_coordinates[0] + slot_offset * (slot - 9)
        logger.debug(f"slot coordinates (if slot > 8 < 18): {slot_x}, {slot_y}")
        return slot_x, slot_y
    elif slot >= 18:
            slot_y = first_chest_slot_coordinates[1] + slot_offset * 2
            slot_x = first_chest_slot_coordinates[0] + slot_offset * (slot - 18)
            logger.debug(f"slot coordinates (if slot >= 18): {slot_x}, {slot_y}")
            return slot_x, slot_y