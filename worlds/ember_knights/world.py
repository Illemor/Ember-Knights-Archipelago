from typing import Any
from collections.abc import Mapping

from worlds.AutoWorld import World

from . import items, locations, regions, rules
from . import options as ek_options

from .items import EmberKnightsItem, item_dictionary
from .locations import location_dictionary

class EmberKnightsWorld(World):
    
    game = "Ember Knights"

    options_dataclass = ek_options.EmberKnightsOptions
    options: ek_options.EmberKnightsOptions

    location_name_to_id = location_dictionary
    item_name_to_id = item_dictionary

    origin_region_name = "Nexus"

    def create_regions(self) -> None:
        regions.create_and_connect_regions(self)
        locations.create_all_locations(self)
    
    def set_rules(self) -> None:
        rules.set_all_rules(self)
    
    def create_items(self) -> None:
        items.create_all_items(self)
    
    def create_item(self,name: str) -> EmberKnightsItem:
        return items.create_one_item(self,name)
    
    def get_filler_item_name(self) -> str:
        return items.get_random_filler_item_name(self)
    
    def fill_slot_data(self) -> Mapping[str, Any]:
        return self.options.as_dict(
            "list","options","here"
        )