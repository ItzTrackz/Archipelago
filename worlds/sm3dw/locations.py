from __future__ import annotations

from enum import Enum
from typing import TYPE_CHECKING, NamedTuple, Dict
import re

from BaseClasses import ItemClassification, Location, LocationProgressType as LPT

from . import items

from .options import Goal, GoldenFlagSanity, BossSanity
if TYPE_CHECKING:
    from . import SM3DWWorld

class LocGroup(str, Enum):
    WORLD_1 = "World 1"
    WORLD_1_GOLD_FLAG = "World 1 Gold Flag"
    WORLD_1_BOSSES = "World 1 Bosses"
    WORLD_2 = "World 2"
    WORLD_2_GOLD_FLAG = "World 2 Gold Flag"
    WORLD_2_BOSSES = "World 2 Bosses"
    WORLD_3 = "World 3"
    WORLD_3_GOLD_FLAG = "World 3 Gold Flag"
    WORLD_3_BOSSES = "World 3 Bosses"
    WORLD_4 = "World 4"
    WORLD_4_GOLD_FLAG = "World 4 Gold Flag"
    WORLD_4_BOSSES = "World 4 Bosses"
    WORLD_5 = "World 5"
    WORLD_5_GOLD_FLAG = "World 5 Gold Flag"
    WORLD_5_BOSSES = "World 5 Bosses"
    WORLD_6 = "World 6"
    WORLD_6_GOLD_FLAG = "World 6 Gold Flag"
    WORLD_6_BOSSES = "World 6 Bosses"
    WORLD_CASTLE = "World Castle"
    WORLD_CASTLE_GOLD_FLAG = "World Castle Gold Flag"
    WORLD_CASTLE_BOSSES = "World Castle Bosses"
    WORLD_BOWSER = "World Bowser"
    WORLD_BOWSER_GOLD_FLAG = "World Bowser Gold Flag"
    WORLD_BOWSER_BOSSES = "World Bowser Bosses"
    WORLD_STAR = "World Star"
    WORLD_STAR_GOLD_FLAG = "World Star Gold Flag"
    WORLD_STAR_BOSSES = "World Star Bosses"
    WORLD_MUSHROOM = "World Mushroom"
    WORLD_MUSHROOM_GOLD_FLAG = "World Mushroom Gold Flag"
    WORLD_MUSHROOM_BOSSES = "World Mushroom Bosses"
    WORLD_FLOWER = "World Flower"
    WORLD_FLOWER_GOLD_FLAG = "World Flower Gold Flag"
    WORLD_FLOWER_BOSSES = "World Flower Bosses"
    WORLD_CROWN = "World Crown"
    WORLD_CROWN_GOLD_FLAG = "World Crown Gold Flag"
    WORLD_CROWN_BOSSES = "World Crown Bosses"


class LocData(NamedTuple):
    id: int
    location_type: LPT = LPT.DEFAULT

world_levels = { #all normal levels that give 3 stars, level clear, and a stamp
    "World 1": ["1-1", "1-2", "1-3", "1-4", "1-5", "1-Castle"], 
    "World 2": ["2-1", "2-2", "2-3", "2-4", "2-5", "2-Tank"], 
    "World 3": ["3-1", "3-2", "3-3", "3-4", "3-5", "3-6", "3-7", "3-Train"],
    "World 4": ["4-1", "4-2", "4-3", "4-4", "4-5", "4-Castle"],
    "World 5": ["5-1", "5-2", "5-3", "5-4", "5-5", "5-6", "5-7", "5-Castle"],
    "World 6": ["6-1", "6-2", "6-3", "6-4", "6-5", "6-6", "6-7", "6-Tank"],
    "World Castle": ["Castle-1", "Castle-2", "Castle-3", "Castle-4", "Castle-5", "Castle-6", "Castle-7", "Castle-Castle"],
    "World Bowser": ["Bowser-1", "Bowser-2", "Bowser-3", "Bowser-4", "Bowser-5", "Bowser-6", "Bowser-7", "Bowser-Train", "Bowser-Castle"],
    "World Star": ["Star-1", "Star-2", "Star-3", "Star-4", "Star-5", "Star-6", "Star-7", "Star-8", "Star-9"],
    "World Mushroom": ["Mushroom-1", "Mushroom-2", "Mushroom-3", "Mushroom-4", "Mushroom-5", "Mushroom-6", "Mushroom-7"],
    "World Flower":["Flower-1", "Flower-2", "Flower-3", "Flower-4", "Flower-5", "Flower-6", "Flower-7", "Flower-8", "Flower-9", "Flower-10", "Flower-11", "Flower-12",],
    "World Crown": ["Crown-Crown (CHAMPIONS ROAD)"]
    }
yeshello = 0 # This is the Location ID

def location_name_with_id(levelv: str, world: SM3DWWorld): 
    global yeshello
    level =  {**{f"{levelv}: Green Star {i + 1}": LocData(yeshello + i)
        for i in range(3)},
        
        f"{levelv}: Stamp": LocData(yeshello + 3),
        
        f"{levelv}: Level Clear": LocData(yeshello + 4)
    }    

    yeshello += 5

    if world.options.golden_flag_sanity.value:
        level[f"{levelv}: Gold Flag"] = LocData(yeshello)
        yeshello += 1

    return level






location_table: Dict[str, LocData] = {
    **level_locations
}





# #create locations for each level in each world









class SM3DWLocation(Location):
    game = "Super Mario 3D World"

def get_location_names_with_ids(location_names: list[str]) -> dict[str, int]:
    return {location_name: LOCATION_NAME_TO_ID[location_name] for location_name in location_names} 

def create_all_locations(world: SM3DWWorld) -> None:
    create_regular_locations(world)
    #create_events(world)

all_worlds_goals = [Goal.option_world_1, Goal.option_world_4, Goal.option_world_castle, Goal.option_world_bowser, Goal.option_world_flower, Goal.option_world_crown]
post_world_1_goals = [Goal.option_world_4, Goal.option_world_castle, Goal.option_world_bowser, Goal.option_world_flower, Goal.option_world_crown]
post_world_4_goals = [Goal.option_world_castle, Goal.option_world_bowser, Goal.option_world_flower, Goal.option_world_crown]
post_world_castle_goals = [Goal.option_world_bowser, Goal.option_world_flower, Goal.option_world_crown]
postgame_goals = [Goal.option_world_flower, Goal.option_world_crown]

def create_regular_locations(world: SM3DWWorld) -> None:
    
    level_locations = {}

    for levels in world_levels.values():
        for level in levels:
            level_locations[level] = location_name_with_id(level, world)




    LOCATION_NAME_TO_ID = {
    **{location_name: data.id for location_name, data in location_table.items()},
    #World 1
    "1-A: Green Star": 32,
    "1-A: Chargin' Chucks Killed": 33,
    "1-A: Level Clear": 281,
    **{f"Crown-Captain Toad: Green Star {n}": LocData(yeshello + (21000) + n) for n in range(1, 6)},
    "1-Captain Toad: Level Clear": 10000,
    "1-Castle: Bowser Killed": 9000,
    #World 2
    "2-A: Green Star": 69,
    "2-A: Big Galoombas Killed": 70,
    "2-A: Level Clear": 10001,
    **{f"2-Mystery House: Green Star {n}": LocData(yeshello + (22000) + n) for n in range(1, 6)},
    "2-Mystery House: Green Star 5": 75,
    "2-Mystery House: Level Clear": 290,
    "2-Sprixie House: Stamp": 76,
    "2-Tank: Tank Killed": 9001,
    #World 3
    "3-A: Green Star": 117,
    "3-A: Magikoopas Killed": 118,
    "3-A: Level Clear": 299,
    "3-B Green Star": 119,
    "3-B: Hisstocrat Killed": 120,
    "3-B: Gold Flag": 121,
    "3-B: Level Clear": 300,
    **{f"3-Captain Toad: Green Star {n}": LocData(yeshello + (23000) + n) for n in range(1, 6)},
    "3-Captain Toad: Level Clear": 301,
    "3-Sprixie House: Stamp": 127,
    "3-Train: Pom Pom Killed": 9002,
    #World 4
    "4-A: Green Star": 158,
    "4-A: Brolders Killed": 159,
    "4-A: Level Clear": 308,
    "4-B: Green Star": 160,
    "4-B: Fire Bros Killed": 161,
    "4-B: Level Clear": 309,
    **{f"4- Mystery House: Green Star {n}": LocData(yeshello + (24000) + n) for n in range(1, 11)},
    "4-Mystery House: Green Star 10": 171,
    "4-Mystery House: Level Clear": 310,
    "4-Sprixie House: Stamp": 172,
    "4-Castle: Brolder Killed": 9003,
    #World 5
    "5-A: Green Star": 213,
    "5-A: Chargin' Chucks Killed": 214,
    "5-A: Level Clear": 319,
    "5-B: Green Star": 215,
    "5-B: Fire Bros Killed": 216,
    "5-B: Level Clear": 320,
    **{f"5-Captain Toad: Green Star {n}": LocData(yeshello + (25000) + n) for n in range(1, 6)},
    "5-Captain Toad: Level Clear": 321,
    "5-Sprixie House: Stamp": 222,
    "5-Castle: King Ka-Thunk Killed": 9004,
    #World 6
    "6-A: Green Star": 263,
    "6-A: Prince Bully Killed": 264,
    "6-A: Level Clear": 330,
    "6-B: Green Star": 265,
    "6-B: Fire Bros Killed": 266,
    "6-B: Level Clear": 331,
    "6-C: Green Star": 267,
    "6-C: Motley Bossblob Killed": 268,
    "6-C: Level Clear": 332,
    **{f"6-Mystery House: Green Star {n}": LocData(yeshello + (26000) + n) for n in range(1, 6)},
    "6-Mystery House: Level Clear": 333,
    "6-Sprixie House: Stamp": 274,
    "6-Tank: Boom Boom Killed": 9005,
    #World Castle (This is also the point where i forgot i had to add level clears)
    "Castle-A: Green Star": 382,
    "Castle-A: Brolder Killed": 383,
    "Castle-A: Level Complete": 384,
    "Castle-B: Green Star": 385,
    "Castle-B: Prince Bully Killed": 386,
    "Castle-B: Level Clear": 387,
    "Castle-C: Green Star": 388,
    "Castle-C: Fire Bros Killed": 389,
    "Castle-C: Level Clear": 390, 
    **{f"Castle-Captain Toad: Green Star {n}": LocData(yeshello + (27000) + n) for n in range(1, 6)},
    "Castle-Captain Toad: Green Star 5": 395,
    "Castle-Captain Toad: Level Clear": 396,
    "Castle-Sprixie: Stamp": 397,
    "Castle-Castle: Bowser Killed": 9006,
    #World Bowser
    "Bowser-A: Green Star": 452,
    "Bowser-A: Green Star": 452,
    "Bowser-A: Gold Flag": 453,
    "Bowser-A: Boss Killed": 454,
    "Bowser-A: Gold Flag": 455,
    "Bowser-A: Level Clear": 456,
    "Bowser-B: Green Star": 457,
    "Bowser-B: Boss Dead": 458,
    "Bowser-B: Gold Flag": 459,
    "Bowser-B: Level Clear": 460,
    **{f"Bowser-Mystery House: Green Star {n}": LocData(yeshello + (28000) + n) for n in range(1, 11)},
    "Bowser-Mystery House: Level Clear": 471,
    "Bowser-Sprixie House: Stamp": 472,
    "Bowser-Bowser: Bowser Killed": 9007,
    #World Star
    **{f"Star-Captain Toad: Green Star {n}": LocData(yeshello + (29000) + n) for n in range(1, 6)},
    "Star-Captain Toad: Level Clear": 532,
    "Star-Sprixie House: Stamp": 533,
    #World Mushroom
    **{f"Mushroom-Mystery House: Green Star {n}": LocData(yeshello + (30000) + n) for n in range(1, 11)},
    "Mushroom-Mystery House: Level Clear": 586,
    #World Flower
    "Flower-12: King Ka-Thunk Killed": 9008,
    "Flower-12: Pom Pom Killed": 9009,
    "Flower-12: Brolder Killed": 9010,
    "Flower-12: Hisstocrats Killed": 9011,
    "Flower-12: Boom Boom Killed": 9012,
    "Flower-12: Motley Bossblob Killed": 9013,
    #World Crown
    "Crown-Sprixie House: Stamp": 664,
    **{f"Crown-Captain Toad: Green Star {n}": LocData(yeshello + (31000) + n) for n in range(1, 6)},
    "Crown-Captain Toad: Level Clear": 670,
    **{f"Crown-Mystery House: Green Star {n}": LocData(yeshello + (32000) + n) for n in range(1, 31)},
    "Crown-Mystery House: Level Clear": 701,
    }






    world_map = world.get_region("World Map")

    world_1 = world.get_region("World 1")
    
    world_castle_bosses = world.get_region("World Castle Bosses")
    world_bowser_bosses = world.get_region("World Bowser Bosses")
    world_star_bosses = world.get_region("World Star Bosses")
    world_mushroom_bosses = world.get_region("World Mushroom Bosses")
    world_flower_bosses = world.get_region("World Flower Bosses")
    world_crown_bosses = world.get_region("World Crown Bosses")


    for level in world_levels["World 1"]:
        world_1.add_locations(level_locations[level], SM3DWLocation)

    if world.option.goal.value == post_world_1_goals: 
        world_2 = world.get_region("World 2")
        world_3 = world.get_region("World 3")
        world_4 = world.get_region("World 4")
        
        for level in world_levels["World 2"]:
            world_2.add_locations(level_locations[level], SM3DWLocation)
        
        for level in world_levels["World 3"]:
            world_3.add_locations(level_locations[level], SM3DWLocation)
        
        for level in world_levels["World 4"]:
            world_4.add_locations(level_locations[level], SM3DWLocation)

    if world.option.goal.value == post_world_4_goals:
        world_5 = world.get_region("World 5")
        world_6 = world.get_region("World 6")
        
        for level in world_levels["World 5"]:
            world_5.add_locations(level_locations[level], SM3DWLocation)
        
        for level in world_levels["World 6"]:
            world_6.add_locations(level_locations[level], SM3DWLocation)

    if world.option.goal.value == post_world_castle_goals:
        world_castle = world.get_region("World Castle")
        world_bowser = world.get_region("World Bowser")
        
        for level in world_levels["World Castle"]:
            world_castle.add_locations(level_locations[level], SM3DWLocation)
        for level in world_levels["World Bowser"]:
            world_bowser.add_locations(level_locations[level], SM3DWLocation)
    if world.option.goal.value == postgame_goals:
        world_star = world.get_region("World Star")
        world_mushroom = world.get_region("World Mushroom")
        world_flower = world.get_region("World Flower")
        world_crown = world.get_region("World Crown")
        
        for level in world_levels["World Star"]:
            world_star.add_locations(level_locations[level], SM3DWLocation)
        
        for level in world_levels["World Mushroom"]:
            world_mushroom.add_locations(level_locations[level], SM3DWLocation)
        
        for level in world_levels["World Flower"]:
            world_flower.add_locations(level_locations[level], SM3DWLocation)
        
        for level in world_levels["World Crown"]:
            world_crown.add_locations(level_locations[level], SM3DWLocation)

    #boss sanity bs

    #World 1 Bosses
    if world.option.boss_sanity.value == 1 or world.option.boss_sanity.value == 3: #1 is big bosses 2 is little bosses 3 is both
        world_1_bosses = world.get_region("World 1 Bosses")

        world_1_bosses.add_locations(get_location_names_with_ids(["1-Castle: Bowser Killed"]), SM3DWLocation)

    if world.option.boss_sanity.value == 2 or world.option.boss_sanity.value == 3:
        world_1_bosses = world.get_region("World 1 Bosses")

        world_1_bosses.add_locations(get_location_names_with_ids(["1-A: Chargin' Chucks Killed"]), SM3DWLocation)

    #World 2-4 Bosses
    if world.option.boss_sanity.value == 1 or world.option.boss_sanity.value == 3 and world.option.goal.value in post_world_1_goals:
        world_2_bosses = world.get_region("World 2 Bosses")
        world_3_bosses = world.get_region("World 3 Bosses")
        world_4_bosses = world.get_region("World 4 Bosses")

        world_2_bosses.add_locations(get_location_names_with_ids(["2-Tank: Tank Killed"]), SM3DWLocation)
        world_3_bosses.add_locations(get_location_names_with_ids(["3-Train: Pom Pom Killed"]), SM3DWLocation)
        world_4_bosses.add_locations(get_location_names_with_ids(["4-Castle: Lava Rock Killed"]), SM3DWLocation)

    if world.option.boss_sanity.value == 2 or world.option.boss_sanity.value == 3 and world.option.goal.value in post_world_1_goals:
        world_2_bosses = world.get_region("World 2 Bosses")
        world_3_bosses = world.get_region("World 3 Bosses")
        world_4_bosses = world.get_region("World 4 Bosses")

        world_2_bosses.add_locations(get_location_names_with_ids(["2-A: Big Galoombas Killed"]), SM3DWLocation)
        world_3_bosses.add_locations(get_location_names_with_ids(["3-A: Magikoopas Killed"]), SM3DWLocation)
        world_3_bosses.add_locations(get_location_names_with_ids(["3-B: Hisstocrat Killed"]), SM3DWLocation)
        world_4_bosses.add_locations(get_location_names_with_ids(["4-A: Brolders Killed"]), SM3DWLocation)
        world_4_bosses.add_locations(get_location_names_with_ids(["4-B: Fire Bros Killed"]), SM3DWLocation)

    #World 5-6 Bosses
    if world.option.boss_sanity.value == 1 or world.option.boss_sanity.value == 3 and world.option.goal.value in post_world_4_goals:
        world_5_bosses = world.get_region("World 5 Bosses")
        world_6_bosses = world.get_region("World 6 Bosses")
        world_castle_bosses = world.get_region("World Castle Bosses")

        world_5_bosses.add_locations(get_location_names_with_ids(["5-Castle: King Ka-Thunk Killed"]), SM3DWLocation)
        world_6_bosses.add_locations(get_location_names_with_ids(["6-Tank: Boom Boom Killed"]), SM3DWLocation)
        world_castle_bosses.add_locations(get_location_names_with_ids(["Castle-Castle: Bowser Killed"]), SM3DWLocation)

    if world.option.boss_sanity.value == 2 or world.option.boss_sanity.value == 3 and world.option.goal.value in post_world_4_goals:
        world_5_bosses = world.get_region("World 5 Bosses")
        world_6_bosses = world.get_region("World 6 Bosses")
        world_castle_bosses = world.get_region("World Castle Bosses")

        world_5_bosses.add_locations(get_location_names_with_ids(["5-A: Chargin' Chucks Killed"]), SM3DWLocation)
        world_5_bosses.add_locations(get_location_names_with_ids(["5-B: Fire Bros Killed"]), SM3DWLocation)
        world_6_bosses.add_locations(get_location_names_with_ids(["6-A: Prince Bully Killed"]), SM3DWLocation)
        world_6_bosses.add_locations(get_location_names_with_ids(["6-B: Fire Bros Killed"]), SM3DWLocation)
        world_6_bosses.add_locations(get_location_names_with_ids(["6-C: Motley Bossblob Killed"]), SM3DWLocation)
        world_castle_bosses.add_locations(get_location_names_with_ids(["Castle-A: Brolder Killed"]), SM3DWLocation)
        world_castle_bosses.add_locations(get_location_names_with_ids(["Castle-B: Prince Bully Killed"]), SM3DWLocation)

    #World Bowser Bosses
    if world.option.boss_sanity.value == 1 or world.option.boss_sanity.value == 3 and world.option.goal.value in post_world_castle_goals:
        world_bowser_bosses = world.get_region("World Bowser Bosses")

        world_bowser_bosses.add_locations(get_location_names_with_ids(["Bowser-Bowser: Bowser Killed"]), SM3DWLocation)

    if world.option.boss_sanity.value == 2 or world.option.boss_sanity.value == 3 and world.option.goal.value in post_world_castle_goals:
        world_bowser_bosses = world.get_region("World Bowser Bosses")

        world_bowser_bosses.add_locations(get_location_names_with_ids(["Bowser-A: Boss Killed"]), SM3DWLocation)
        world_bowser_bosses.add_locations(get_location_names_with_ids(["Bowser-B: Boss Dead"]), SM3DWLocation)

    #World Star-Flower Bosses
    if world.option.boss_sanity.value == 2 or world.option.boss_sanity.value == 3 and world.option.goal.value in postgame_goals:
        world_star_bosses = world.get_region("World Star Bosses")
        world_mushroom_bosses = world.get_region("World Mushroom Bosses")
        world_flower_bosses = world.get_region("World Flower Bosses")

        world_flower_bosses.add_locations(get_location_names_with_ids(["Flower-12: King Ka-Thunk Killed"]), SM3DWLocation)
        world_flower_bosses.add_locations(get_location_names_with_ids(["Flower-12: Pom Pom Killed"]), SM3DWLocation)
        world_flower_bosses.add_locations(get_location_names_with_ids(["Flower-12: Brolder Killed"]), SM3DWLocation)
        world_flower_bosses.add_locations(get_location_names_with_ids(["Flower-12: Hisstocrats Killed"]), SM3DWLocation)
        world_flower_bosses.add_locations(get_location_names_with_ids(["Flower-12: Boom Boom Killed"]), SM3DWLocation)
        world_flower_bosses.add_locations(get_location_names_with_ids(["Flower-12: Motley Bossblob Killed"]), SM3DWLocation)

    #if world.option.randomize_worlds and world.option.goal.value == (Goal.option_world_1, Goal.option_world_4) :
    

    
    

# def create_events(world: SM3DWWorld) -> None:
#     #Make it so when you beat a level, it unlocks the next level in the world. This is done by creating an event for each level that unlocks the next level.
#     world_1 = world.get_region("World 1")