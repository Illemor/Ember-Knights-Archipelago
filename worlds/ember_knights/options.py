from dataclasses import dataclass

from Options import Choice, OptionGroup, PerGameCommonOptions #, Range, Toggle

class Example(Choice):
    display_name = "Example Option"
    
    option_cool = 1
    option_lame = 2
    option_sick = 3

    default = option_cool

@dataclass
class EmberKnightsOptions(PerGameCommonOptions):
    example_option: Example

option_groups = [
    OptionGroup("Group 1", [Example])
]

option_presets = {
    "crazy": 
    {
        "example_option": 3
    }
}