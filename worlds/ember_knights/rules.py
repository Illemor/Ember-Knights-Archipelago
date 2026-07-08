from typing import TYPE_CHECKING

#from rule_builder.options import OptionFilter
from rule_builder.rules import Has#, HasAll, Rule


if TYPE_CHECKING:
    from .world import EmberKnightsWorld

def set_all_rules(world: EmberKnightsWorld) -> None:
    set_all_entrance_rules(world)
    set_all_location_rules(world)
    set_completion_condition(world)

def set_all_entrance_rules(world: EmberKnightsWorld) -> None:
   world.set_rule(world.get_entrance("fake entrance"), Has("FakeKey"))

def set_all_location_rules(world: EmberKnightsWorld) -> None:
    world.set_rule(world.get_location("fake location"), Has("lockpick"))

def set_completion_condition(world: EmberKnightsWorld) -> None:
    world.set_completion_rule(Has("Winning"))