import minescript, time, random
from Library.tools import find_text_in_item_nbt_in_container, click_on_item, info_log
from mouse_movement import look_at
mobs = {
    "zombie" : "entity.minecraft.zombie"
}

entities = minescript.entities()
def find_entities(entity_type):
    info_log("[find_entities]")
    entities_found = []
    entities = minescript.entities()
    for entity in entities:
        if entity.type == entity_type:
            entities_found.append(entity)
    if entities_found is None:
        info_log("no entities found.")
        info_log("[exit find_entities: 1]")
        return None
    info_log("[exit find_entities: 0]")
    return entities_found

entities = find_entities(mobs["zombie"])

position = entities[0].position
while True:
    look_at(position)
    
#then, once we know there's a zombie, get it's position, then look at it. even if the "look at it" function ain't the best
#rn, who cares, you're here to enjoy yourself
#knowing it's health may also be useful, but eh, we don't know if we need ittt
#once you're looking at it, see if you can already hit it. if not, walk towards it, constantly checking if you're already there
#(probably we're gonna need a different)