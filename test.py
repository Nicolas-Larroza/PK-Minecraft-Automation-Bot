from minescript import echo #type:ignore
from java import JavaClass #type:ignore
import time
import minescript
Minecraft = JavaClass("net.minecraft.client.Minecraft")
containerInput = JavaClass("net.minecraft.world.inventory.ContainerInput")
minecraft = Minecraft.getInstance()

def closeContainer():
    minecraft.player.closeContainer()
def click(slot):
    #the 0 after slot means left click
    minecraft.gameMode.handleContainerInput(minecraft.player.containerMenu.containerId, slot, 0, containerInput.PICKUP, minecraft.player)
while True:
    time.sleep(1)
    if minescript.container_get_items() != None:
        time.sleep(1)
        minecraft.gameMode.handleContainerInput(minecraft.player.containerMenu.containerId, 0, 0, containerInput.PICKUP, minecraft.player)
        time.sleep(1)
        