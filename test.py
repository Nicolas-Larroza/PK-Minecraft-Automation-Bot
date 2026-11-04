import minescript
def get_item_information(name):
    inv = minescript.player_inventory()
    # order goes: item's nbt, item's slot. should only have that.
    item_information = []
    for item in inv:
        if name in item.nbt:
            item_information += [item.nbt, item.slot]
            break
    if item_information == []:
        raise Exception("Item searched with function get_item_information could not be found.")
    return item_information
while True:
    container =minescript.container_get_items()
    if container != None:
        container =minescript.container_get_items()
        max_slot = max([item.slot for item in container])
        print(max_slot)
        break