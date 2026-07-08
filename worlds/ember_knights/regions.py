from typing import TYPE_CHECKING

from BaseClasses import Region #, Entrance

if TYPE_CHECKING:
    from .world import EmberKnightsWorld

def create_and_connect_regions(world: EmberKnightsWorld) -> None:
    create_all_regions(world)
    connect_regions(world)
    
def create_all_regions(world: EmberKnightsWorld) -> None:
    nexus = Region("Nexus",world.player, world.multiworld)

    regions = [nexus]

    world.multiworld.regions += regions

def connect_regions(world: EmberKnightsWorld) -> None:
    nexus = world.get_region("Nexus")
    fakeRegion = world.get_region("fake")

    nexus.connect(fakeRegion, "nexus to fake")


