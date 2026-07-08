from typing import TYPE_CHECKING

from BaseClasses import ItemClassification, Location

from . import items

if TYPE_CHECKING:
    from .world import EmberKnightsWorld

location_dictionary = {
    "name": 1
}

class EmberKnightsLocation(Location):
    game = "Ember Knights"

def get_location_names_with_ids(location_names: list[str]) -> dict[str, int | None]:
    return {location_name: location_dictionary[location_name] for location_name in location_names}

def create_all_locations(world: EmberKnightsWorld) -> None:
    create_regular_locations(world)
    create_events(world)

def create_regular_locations(world: EmberKnightsWorld) -> None:
    nexus = world.get_region("Nexus")
    nexus.add_locations(get_location_names_with_ids(["fake_location"]))

def create_events(world: EmberKnightsWorld) -> None:
    nexus = world.get_region("Nexus")
    nexus.add_event("Final Boss", "Winning", location_type=EmberKnightsLocation, item_type=items.EmberKnightsItem)