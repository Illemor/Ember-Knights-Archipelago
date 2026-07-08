from BaseClasses import Item, ItemClassification

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .world import EmberKnightsWorld

item_dictionary = {
    "name": 1
}

class EmberKnightsItem(Item):
    game = "Ember Knights"

def get_random_filler_item_name(world: EmberKnightsWorld) -> str:
    return "A Filler Item" # <TODO> Replace with filler logic

def create_all_items(world: EmberKnightsWorld) -> None:
    itempool: list[Item] = []
    world.multiworld.itempool+=itempool

def create_one_item(world: EmberKnightsWorld, name: str) -> EmberKnightsItem:
    # <TODO> Create Item from Name
    return EmberKnightsItem(name, ItemClassification.filler,item_dictionary[name],world.player)

