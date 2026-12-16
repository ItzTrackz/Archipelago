from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Entrance, Region

from test.hosting import world
from worlds.apquest import regions
from .options import Goal, GoldenFlagSanity, BossSanity
from .locations import all_worlds_goals, post_world_1_goals, post_world_4_goals, post_world_castle_goals, postgame_goals

if TYPE_CHECKING:
    from . import SM3DWWorld

def create_and_connect_regions(world: SM3DWWorld) -> None:
    create_all_regions(world)
    connect_regions(world)


def create_all_regions(world: SM3DWWorld) -> None:

    world_map = Region("World Map", world.player, world.multiworld)

    regions = [world_map]
    
    world_1 = Region("World 1", world.player, world.multiworld)
    regions.append(world_1)

    if world.options.goal.value in post_world_1_goals:
        world_2 = Region("World 2", world.player, world.multiworld)
        world_3 = Region("World 3", world.player, world.multiworld)
        world_4 = Region("World 4", world.player, world.multiworld)
        regions.append(world_2)
        regions.append(world_3)
        regions.append(world_4)

    if world.options.goal.value in post_world_4_goals:
        world_5 = Region("World 5", world.player, world.multiworld)
        world_6 = Region("World 6", world.player, world.multiworld)
        world_castle = Region("World Castle", world.player, world.multiworld)
        regions.append(world_5)
        regions.append(world_6)
        regions.append(world_castle)

    if world.options.goal.value in post_world_castle_goals:
        world_bowser = Region("World Bowser", world.player, world.multiworld)
        regions.append(world_bowser)

    if world.options.goal.value in postgame_goals:
        world_star = Region("World Star", world.player, world.multiworld)
        world_mushroom = Region("World Mushroom", world.player, world.multiworld)
        world_flower = Region("World Flower", world.player, world.multiworld)
        regions.append(world_star)
        regions.append(world_mushroom)
        regions.append(world_flower)

    if world.options.goal.value == Goal.option_world_crown:
        world_crown = Region("World Crown", world.player, world.multiworld)
        regions.append(world_crown)

    if world.options.golden_flag_sanity.value:
        world_1_golden_flags = Region("World 1 Golden Flags", world.player, world.multiworld)
        regions.append(world_1_golden_flags)

    if world.options.boss_sanity.value:
        world_1_bosses = Region("World 1 Bosses", world.player, world.multiworld)
        regions.append(world_1_bosses)

    if world.options.golden_flag_sanity.value and world.options.goal.value in post_world_1_goals:
        world_2_golden_flags = Region("World 2 Golden Flags", world.player, world.multiworld)
        world_3_golden_flags = Region("World 3 Golden Flags", world.player, world.multiworld)
        world_4_golden_flags = Region("World 4 Golden Flags", world.player, world.multiworld)
        regions.append(world_4_golden_flags)
        regions.append(world_2_golden_flags)
        regions.append(world_3_golden_flags)

    if world.options.boss_sanity.value and world.options.goal.value in post_world_1_goals:
        world_2_bosses = Region("World 2 Bosses", world.player, world.multiworld)
        world_3_bosses = Region("World 3 Bosses", world.player, world.multiworld)
        world_4_bosses = Region("World 4 Bosses", world.player, world.multiworld)
        regions.append(world_2_bosses)
        regions.append(world_3_bosses)
        regions.append(world_4_bosses)

    if world.options.golden_flag_sanity.value and world.options.goal.value in post_world_4_goals:
        world_5_golden_flags = Region("World 5 Golden Flags", world.player, world.multiworld)
        world_6_golden_flags = Region("World 6 Golden Flags", world.player, world.multiworld)
        world_castle_golden_flags = Region("World Castle Golden Flags", world.player, world.multiworld)
        regions.append(world_5_golden_flags)
        regions.append(world_6_golden_flags)
        regions.append(world_castle_golden_flags)

    if world.options.boss_sanity.value and world.options.goal.value in post_world_4_goals:
        world_5_bosses = Region("World 5 Bosses", world.player, world.multiworld)
        world_6_bosses = Region("World 6 Bosses", world.player, world.multiworld)
        world_castle_bosses = Region("World Castle Bosses", world.player, world.multiworld)
        regions.append(world_5_bosses)
        regions.append(world_6_bosses)
        regions.append(world_castle_bosses)

    if world.options.golden_flag_sanity.value and world.options.goal.value in post_world_castle_goals:
        world_bowser_golden_flags = Region("World Bowser Golden Flags", world.player, world.multiworld)
        regions.append(world_bowser_golden_flags)

    if world.options.boss_sanity.value and world.options.goal.value in post_world_castle_goals:
        world_bowser_bosses = Region("World Bowser Bosses", world.player, world.multiworld)
        regions.append(world_bowser_bosses)

    if world.options.golden_flag_sanity.value and world.options.goal.value in postgame_goals:
        world_star_golden_flags = Region("World Star Golden Flags", world.player, world.multiworld)
        world_mushroom_golden_flags = Region("World Mushroom Golden Flags", world.player, world.multiworld)
        world_flower_golden_flags = Region("World Flower Golden Flags", world.player, world.multiworld)
        regions.append(world_star_golden_flags)
        regions.append(world_mushroom_golden_flags)
        regions.append(world_flower_golden_flags)

    if world.options.boss_sanity.value and world.options.goal.value in postgame_goals:
        world_flower_bosses = Region("World Flower Bosses", world.player, world.multiworld)
        regions.append(world_flower_bosses)

    if world.options.golden_flag_sanity.value and world.options.goal.value in postgame_goals:
        world_crown_golden_flags = Region("World Crown Golden Flags", world.player, world.multiworld)
        regions.append(world_crown_golden_flags)

    if world.options.boss_sanity.value and world.options.goal.value == (Goal.option_world_crown):
        world_crown_bosses = Region("World Crown Bosses", world.player, world.multiworld)
        regions.append(world_crown_bosses)

    world.multiworld.regions += regions
    
    

def connect_regions(world: SM3DWWorld) -> None:

    world_map = world.get_region("World Map")    
    world_1 = world.get_region("World 1")
    world_map.connect(world_1, "World Map to World 1")
    world_goal = world.options.goal.value
    
    if world_goal in [Goal.option_world_4, Goal.option_world_castle, Goal.option_world_bowser, Goal.option_world_flower, Goal.option_world_crown]:
        world_2 = world.get_region("World 2")
        world_3 = world.get_region("World 3")
        world_4 = world.get_region("World 4")
        world_1.connect(world_2, "World 1 to World 2")
        world_2.connect(world_3, "World 2 to World 3")
        world_3.connect(world_4, "World 3 to World 4")

    if world_goal in [Goal.option_world_castle, Goal.option_world_bowser, Goal.option_world_flower, Goal.option_world_crown]:
        world_5 = world.get_region("World 5")
        world_6 = world.get_region("World 6")
        world_castle = world.get_region("World Castle")
        world_1.connect(world_5, "World 4 to World 5")
        world_5.connect(world_6, "World 5 to World 6")
        world_6.connect(world_castle, "World 6 to World Castle")

    if world_goal in [Goal.option_world_bowser, Goal.option_world_flower, Goal.option_world_crown]:
        world_bowser = world.get_region("World Bowser")
        world_castle.connect(world_bowser, "World Castle to World Bowser")

    if world_goal in [Goal.option_world_flower, Goal.option_world_crown]:
        world_star = world.get_region("World Star")
        world_mushroom = world.get_region("World Mushroom")
        world_flower = world.get_region("World Flower")
        world_bowser.connect(world_star, "World Bowser to World Star")
        world_star.connect(world_mushroom, "World Star to World Mushroom")
        world_mushroom.connect(world_flower, "World Mushroom to World Flower")

    if world_goal == Goal.option_world_crown:
        world_crown = world.get_region("World Crown")
        world_flower = world.get_region("World Flower") # Intriguingly, this seems to not carry from line 165. Could be worth merging into a nested if?
        world_flower.connect(world_crown, "World Flower to World Crown")

    if world.options.golden_flag_sanity.value:
        if world_goal == (Goal.option_world_1, Goal.option_world_4, Goal.option_world_castle, Goal.option_world_bowser, Goal.option_world_flower, Goal.option_world_crown):
            world_1_golden_flags = world.get_region("World 1 Golden Flags")
            world_1.connect(world_1_golden_flags, "World 1 to World 1 Golden Flags")
            
        if world_goal == (Goal.option_world_4, Goal.option_world_castle, Goal.option_world_bowser, Goal.option_world_flower, Goal.option_world_crown):
            world_2_golden_flags = world.get_region("World 2 Golden Flags")
            world_3_golden_flags = world.get_region("World 3 Golden Flags")
            world_4_golden_flags = world.get_region("World 4 Golden Flags")
            world_1_golden_flags.connect(world_2_golden_flags, "World 1 to World 2 Golden Flags")
            world_2_golden_flags.connect(world_3_golden_flags, "World 2 Golden Flags to World 3 Golden Flags")
            world_3_golden_flags.connect(world_4_golden_flags, "World 3 Golden Flags to World 4 Golden Flags")

        if world_goal == (Goal.option_world_castle, Goal.option_world_bowser, Goal.option_world_flower, Goal.option_world_crown):
            world_5_golden_flags = world.get_region("World 5 Golden Flags")
            world_6_golden_flags = world.get_region("World 6 Golden Flags")
            world_castle_golden_flags = world.get_region("World Castle Golden Flags")
            world_4_golden_flags.connect(world_5_golden_flags, "World 4 to World 5 Golden Flags")
            world_5_golden_flags.connect(world_6_golden_flags, "World 5 to World 6 Golden Flags")
            world_6_golden_flags.connect(world_castle_golden_flags, "World 6 to World Castle Golden Flags")

        if world_goal == (Goal.option_world_bowser, Goal.option_world_flower, Goal.option_world_crown):
            world_bowser_golden_flags = world.get_region("World Bowser Golden Flags")
            world_castle_golden_flags.connect(world_bowser_golden_flags, "World Castle Golden Flags to World Bowser Golden Flags")

        if world_goal == (Goal.option_world_flower, Goal.option_world_crown):
            world_star_golden_flags = world.get_region("World Star Golden Flags")
            world_mushroom_golden_flags = world.get_region("World Mushroom Golden Flags")
            world_flower_golden_flags = world.get_region("World Flower Golden Flags")
            world_bowser_golden_flags.connect(world_star_golden_flags, "World Bowser Golden Flags to World Star Golden Flags")
            world_star_golden_flags.connect(world_mushroom_golden_flags, "World Star Golden Flags to World Mushroom Golden Flags")
            world_mushroom_golden_flags.connect(world_flower_golden_flags, "World Mushroom Golden Flags to World Flower Golden Flags")

        if world_goal == Goal.option_world_crown:
            world_crown_golden_flags = world.get_region("World Crown Golden Flags")
            world_flower_golden_flags = world.get_region("World Flower Golden Flags") # See previous comment on Line 172. Seems to be the same issue.
            world_flower_golden_flags.connect(world_crown_golden_flags, "World Flower Golden Flags to World Crown Golden Flags")

    if world.options.boss_sanity.value:
        if world_goal in [Goal.option_world_1, Goal.option_world_4, Goal.option_world_castle, Goal.option_world_bowser, Goal.option_world_flower, Goal.option_world_crown]:
            world_1_bosses = world.get_region("World 1 Bosses")
            world_1.connect(world_1_bosses, "World 1 to World 1 Bosses")

        if world_goal in [Goal.option_world_4, Goal.option_world_castle, Goal.option_world_bowser, Goal.option_world_flower, Goal.option_world_crown]:
            world_2_bosses = world.get_region("World 2 Bosses")
            world_3_bosses = world.get_region("World 3 Bosses")
            world_4_bosses = world.get_region("World 4 Bosses")
            world_1_bosses.connect(world_2_bosses, "World 1 to World 2 Bosses")
            world_2_bosses.connect(world_3_bosses, "World 2 Bosses to World 3 Bosses")
            world_3_bosses.connect(world_4_bosses, "World 3 Bosses to World 4 Bosses")

    if world.options.golden_flag_sanity.value and world.options.goal.value == (Goal.option_world_castle, Goal.option_world_bowser, Goal.option_world_flower, Goal.option_world_crown):
        world_5_golden_flags = world.get_region("World 5 Golden Flags")
        world_6_golden_flags = world.get_region("World 6 Golden Flags")
        world_castle_golden_flags = world.get_region("World Castle Golden Flags")
        world_4_golden_flags.connect(world_5_golden_flags, "World 4 to World 5 Golden Flags")
        world_5_golden_flags.connect(world_6_golden_flags, "World 5 to World 6 Golden Flags")
        world_6_golden_flags.connect(world_castle_golden_flags, "World 6 to World Castle Golden Flags")

    if world.options.boss_sanity.value and world.options.goal.value == (Goal.option_world_castle, Goal.option_world_bowser, Goal.option_world_flower, Goal.option_world_crown):
        world_5_bosses = world.get_region("World 5 Bosses")
        world_6_bosses = world.get_region("World 6 Bosses")
        world_castle_bosses = world.get_region("World Castle Bosses")
        world_4_bosses.connect(world_5_bosses, "World 4 to World 5 Bosses")
        world_5_bosses.connect(world_6_bosses, "World 5 to World 6 Bosses")
        world_6_bosses.connect(world_castle_bosses, "World 6 to World Castle Bosses")

    if world.options.golden_flag_sanity.value and world.options.goal.value == (Goal.option_world_bowser, Goal.option_world_flower, Goal.option_world_crown):
        world_bowser_golden_flags = world.get_region("World Bowser Golden Flags")
        world_castle_bosses.connect(world_bowser_golden_flags, "World Castle Bosses to World Bowser Golden Flags")

    if world.options.boss_sanity.value == True and world.options.goal.value == (Goal.option_world_bowser, Goal.option_world_flower, Goal.option_world_crown):
        world_bowser_bosses = world.get_region("World Bowser Bosses")
        world_castle_bosses.connect(world_bowser_bosses, "World Castle Bosses to World Bowser Bosses")

    if world.options.golden_flag_sanity.value == True and world.options.goal.value in [Goal.option_world_flower, Goal.option_world_crown]:
        world_star_golden_flags = world.get_region("World Star Golden Flags")
        world_mushroom_golden_flags = world.get_region("World Mushroom Golden Flags")
        world_flower_golden_flags = world.get_region("World Flower Golden Flags")
        world_bowser_golden_flags.connect(world_star_golden_flags, "World Bowser Golden Flags to World Star Golden Flags")
        world_star_golden_flags.connect(world_mushroom_golden_flags, "World Star Golden Flags to World Mushroom Golden Flags")
        world_mushroom_golden_flags.connect(world_flower_golden_flags, "World Mushroom Golden Flags to World Flower Golden Flags")

    if world.options.boss_sanity.value and world.options.goal.value in [Goal.option_world_flower, Goal.option_world_crown]:
        world_star_bosses = world.get_region("World Star Bosses")
        world_mushroom_bosses = world.get_region("World Mushroom Bosses")
        world_flower_bosses = world.get_region("World Flower Bosses")
        world_bowser_bosses.connect(world_star_bosses, "World Bowser Bosses to World Star Bosses")
        world_star_bosses.connect(world_mushroom_bosses, "World Star Bosses to World Mushroom Bosses")
        world_mushroom_bosses.connect(world_flower_bosses, "World Mushroom Bosses to World Flower Bosses")

        if world_goal == (Goal.option_world_crown):
            world_crown_bosses = world.get_region("World Crown Bosses")
            world_flower_bosses = world.get_region("World Flower Bosses")
            world_flower_bosses.connect(world_crown_bosses, "World Flower Bosses to World Crown Bosses")