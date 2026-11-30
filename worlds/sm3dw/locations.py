from __future__ import annotations

from enum import Enum
from typing import TYPE_CHECKING, NamedTuple
import re

from BaseClasses import ItemClassification, Location, LocationProgressType as LPT

from . import items

from .options import Goal, GoldenFlagSanity, BossSanity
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


world_1_locations = { 
    **{ f"{level} - Green Star {star}": LocData(yeshello + i + 1) for star in range(1, 4) for i, (level) in enumerate(world_levels["World 1"]) }, 
    **{ f"{level} - Stamp": LocData(yeshello + i + 1) for i, (level) in enumerate(world_levels["World 1"]) },
    **{ f"{level} - Level Clear": LocData(yeshello + i + 1) for i, (level) in enumerate(world_levels["World 1"]) },

    **{f"1-Captain Toad - Green Star {star}": LocData(yeshello + i + 1) for star in range(1, 6) for i in range(1, 6)},
    "1-Captain Toad - Level Clear": LocData(yeshello + 1),


    }
# extra levels 




# def location_name_with_id(levelv: str): 
#     global yeshello
    
#     if not SM3DWWorld.options.golden_flag_sanity.value == 0: #without flag sanity
#         level =  {**{f"{levelv}: Green Star {i + 1}": LocData(yeshello + i)
#             for i in range(3)},
            
#             f"{levelv}: Stamp": yeshello + 3,
        
#             f"{levelv}: Level Clear": yeshello + 4
#             }
#         yeshello += 5

#     if SM3DWWorld.options.golden_flag_sanity.value: #with flag sanity
#         level =  {**{f"{levelv}: Green Star {i + 1}": LocData(yeshello + i)
#           for i in range(3)},
                    
#             f"{levelv}: Stamp": yeshello + 3,
                
#             f"{levelv}: Level Clear": yeshello + 4,

#             f"{levelv}: Gold Flag":  yeshello + 5
#             }
#         yeshello += 6 # AWESOME variable name i must say
#     return level


# level_locations = {}





# for levels in world_levels.values():
#     for level in levels:
#         level_locations[level] = location_name_with_id(level)

# #create locations for each level in each world







LOCATION_NAME_TO_ID = {
    #World 1
    "1-1: Gold Flag": 5,
    "1-1: Green Star 1": 1,
    "1-1: Green Star 2": 2,
    "1-1: Green Star 3": 3,
    "1-1: Stamp": 4,
    
    "1-1: Level Clear": 275,
    "1-2: Green Star 1": 6,
    "1-2: Green Star 2": 7,
    "1-2: Green Star 3": 8,
    "1-2: Stamp": 9,
    "1-2: Gold Flag": 10,
    "1-2: Level Clear": 276,
    "1-3: Green Star 1": 11,
    "1-3: Green Star 2": 12,
    "1-3: Green Star 3": 13,
    "1-3: Stamp": 14,
    "1-3: Gold Flag": 15,
    "1-3: Level Clear": 277,
    "1-4: Green Star 1": 16,
    "1-4: Green Star 2": 17,
    "1-4: Green Star 3": 18,
    "1-4: Stamp": 19,
    "1-4: Gold Flag": 20,
    "1-4: Level Clear": 278,
    "1-5: Green Star 1": 21,
    "1-5: Green Star 2": 22,
    "1-5: Green Star 3": 23,
    "1-5: Stamp": 24,
    "1-5: Gold Flag": 25,
    "1-5: Level Clear": 279,
    "1-Castle: Green Star 1": 26,
    "1-Castle: Green Star 2": 27,
    "1-Castle: Green Star 3": 28,
    "1-Castle: Stamp": 29,
    "1-Castle: Gold Flag": 30,
    "1-Castle: Bowser Killed?": 31,
    "1-Castle: Level Clear": 280,
    "1-A: Green Star": 32,
    "1-A: Chargin' Chucks Killed": 33,
    "1-A: Level Clear": 281,
    "1-Captain Toad: Green Star 1": 34,
    "1-Captain Toad: Green Star 2": 35,
    "1-Captain Toad: Green Star 3": 36,
    "1-Captain Toad: Green Star 4": 37,
    "1-Captain Toad: Green Star 5": 38,
    #World 2
    "2-1: Green Star 1": 39,
    "2-1: Green Star 2": 40,
    "2-1: Green Star 3": 41,
    "2-1: Stamp": 42,
    "2-1: Gold Flag": 43,
    "2-1: Level Clear": 283,
    "2-2: Green Star 1": 44,
    "2-2: Green Star 2": 45,
    "2-2: Green Star 3": 46,
    "2-2: Stamp": 47,
    "2-2: Gold Flag": 48,
    "2-2: Level Clear": 284,
    "2-3: Green Star 1": 49,
    "2-3: Green Star 2": 50,
    "2-3: Green Star 3": 51,
    "2-3: Stamp": 52,
    "2-3: Gold Flag": 53,
    "2-3: Level Clear": 285,
    "2-4: Green Star 1": 54,
    "2-4: Green Star 2": 55,
    "2-4: Green Star 3": 56,
    "2-4: Stamp": 57,
    "2-4: Gold Flag": 58,
    "2-4: Level Clear": 286,
    "2-5: Green Star 1": 59,
    "2-5: Green Star 2": 60,
    "2-5: Green Star 3": 61,
    "2-5: Stamp": 62,
    "2-5: Gold Flag": 63,
    "2-5: Level Clear": 287,
    "2-Tank: Green Star 1": 64,
    "2-Tank: Green Star 2": 65,
    "2-Tank: Green Star 3": 66,
    "2-Tank: Stamp": 67,
    "2-Tank: Gold Flag": 68,
    "2-Tank: Level Clear": 288,
    "2-A: Green Star": 69,
    "2-A: Big Galoombas Killed": 70,
    "2-Mystery House: Green Star 1": 71,
    "2-Mystery House: Green Star 2": 72,
    "2-Mystery House: Green Star 3": 73,
    "2-Mystery House: Green Star 4": 74,
    "2-Mystery House: Green Star 5": 75,
    "2-Mystery House: Level Clear": 290,
    "2-Sprixie House: Stamp": 76,
    #World 3
    "3-1: Green Star 1": 77,
    "3-1: Green Star 2": 78,
    "3-1: Green Star 3": 79,
    "3-1: Stamp": 80,
    "3-1: Gold Flag": 81,
    "3-1: Level Clear": 291,
    "3-2: Green Star 1": 82,
    "3-2: Green Star 2": 83,
    "3-2: Green Star 3": 84,
    "3-2: Stamp": 85,
    "3-2: Gold Flag": 86,
    "3-2: Level Clear": 292,
    "3-3: Green Star 1": 87,
    "3-3: Green Star 2": 88,
    "3-3: Green Star 3": 89,
    "3-3: Stamp": 90,
    "3-3: Gold Flag": 91,
    "3-3: Level Clear": 293,
    "3-4: Green Star 1": 92,
    "3-4: Green Star 2": 93,
    "3-4: Green Star 3": 94,
    "3-4: Stamp": 95,
    "3-4: Gold Flag": 96,
    "3-4: Level Clear": 294,
    "3-5: Green Star 1": 97,
    "3-5: Green Star 2": 98,
    "3-5: Green Star 3": 99,
    "3-5: Stamp": 100,
    "3-5: Gold Flag": 101,
    "3-1: Level Clear": 295,
    "3-6: Green Star 1": 102,
    "3-6: Green Star 2": 103,
    "3-6: Green Star 3": 104,
    "3-6: Stamp": 105,
    "3-6: Gold Flag": 106,
    "3-6: Level Clear": 296,
    "3-7: Green Star 1": 107,
    "3-7: Green Star 2": 108,
    "3-7: Green Star 3": 109,
    "3-7: Stamp": 110,
    "3-7: Gold Flag": 111,
    "3-7: Level Clear": 297,
    "3-Train: Green Star 1": 112,
    "3-Train: Green Star 2": 113,
    "3-Train: Green Star 3": 114,
    "3-Train: Stamp": 115,
    "3-Train: Gold Flag": 116,
    "3-Train: Level Clear": 298,
    "3-A: Green Star": 117,
    "3-A: Magikoopas Killed": 118,
    "3-A: Level Clear": 299,
    "3-B Green Star": 119,
    "3-B: Hisstocrat Killed": 120,
    "3-B: Gold Flag": 121,
    "3-B: Level Clear": 300,
    "3-Toad House: Green Star 1": 122,
    "3-Toad House: Green Star 2": 123,
    "3-Toad House: Green Star 3": 124,
    "3-Toad House: Green Star 4": 125,
    "3-Toad House: Green Star 5": 126,
    "3-Toad House: Level Clear": 301,
    "3-Sprixie House: Stamp": 127,
    #World 4
    "4-1: Green Star 1": 128,
    "4-1: Green Star 2": 129,
    "4-1: Green Star 3": 130,
    "4-1: Stamp": 131,
    "4-1: Gold Flag": 132,
    "4-1: Level Clear": 302,
    "4-2: Green Star 1": 133,
    "4-2: Green Star 2": 134,
    "4-2: Green Star 3": 135,
    "4-2: Stamp": 136,
    "4-2: Gold Flag": 137,
    "4-2: Level Clear": 303,
    "4-3: Green Star 1": 138,
    "4-3: Green Star 2": 139,
    "4-3: Green Star 3": 140,
    "4-3: Stamp": 141,
    "4-3: Gold Flag": 142,
    "4-3: Level Clear": 304,
    "4-4: Green Star 1": 143,
    "4-4: Green Star 2": 144,
    "4-4: Green Star 3": 145,
    "4-4: Stamp": 146,
    "4-4: Gold Flag": 147,
    "4-4: Level Clear": 305,
    "4-5: Green Star 1": 148,
    "4-5: Green Star 2": 149,
    "4-5: Green Star 3": 150,
    "4-5: Stamp": 151,
    "4-5: Gold Flag": 152,
    "4-5: Level Clear": 306,
    "4-Castle: Green Star 1": 153,
    "4-Castle: Green Star 2": 154,
    "4-Castle: Green Star 3": 155,
    "4-Castle: Stamp": 156,
    "4-Castle: Gold Flag": 157,
    "4-Castle: Level Clear": 307,
    "4-A: Green Star": 158,
    "4-A: Brolders Killed": 159,
    "4-A: Level Clear": 308,
    "4-B: Green Star": 160,
    "4-B: Fire Bros Killed": 161,
    "4-B: Level Clear": 309,
    "4-Mystery House: Green Star 1": 162,
    "4-Mystery House: Green Star 2": 163,
    "4-Mystery House: Green Star 3": 164,
    "4-Mystery House: Green Star 4": 165,
    "4-Mystery House: Green Star 5": 166,
    "4-Mystery House: Green Star 6": 167,
    "4-Mystery House: Green Star 7": 168,
    "4-Mystery House: Green Star 8": 169,
    "4-Mystery House: Green Star 9": 170,
    "4-Mystery House: Green Star 10": 171,
    "4-Mystery House: Level Clear": 310,
    "4-Sprixie House: Stamp": 172,
    #World 5
    "5-1: Green Star 1": 173,
    "5-1: Green Star 2": 174,
    "5-1: Green Star 3": 175,
    "5-1: Stamp": 176,
    "5-1: Gold Flag": 177,
    "5-1: Level Clear": 311,
    "5-2: Green Star 1": 178,
    "5-2: Green Star 2": 179,
    "5-2: Green Star 3": 180,
    "5-2: Stamp": 181,
    "5-2: Gold Flag": 182,
    "5-2: Level Clear": 312,
    "5-3: Green Star 1": 183,
    "5-3: Green Star 2": 184,
    "5-3: Green Star 3": 185,
    "5-3: Stamp": 186,
    "5-3: Gold Flag": 187,
    "5-3: Level Clear": 313,
    "5-4: Green Star 1": 188,
    "5-4: Green Star 2": 189,
    "5-4: Green Star 3": 190,
    "5-4: Stamp": 191,
    "5-4: Gold Flag": 192,
    "5-4: Level Clear": 314,
    "5-5: Green Star 1": 193,
    "5-5: Green Star 2": 194,
    "5-5: Green Star 3": 195,
    "5-5: Stamp": 196,
    "5-5: Gold Flag": 197,
    "5-5: Level Clear": 315,
    "5-6: Green Star 1": 198,
    "5-6: Green Star 2": 199,
    "5-6: Green Star 3": 200,
    "5-6: Stamp": 201,
    "5-6: Gold Flag": 202,
    "5-6: Level Clear": 316,
    "5-7: Green Star 1": 203,
    "5-7: Green Star 2": 204,
    "5-7: Green Star 3": 205,
    "5-7: Stamp": 206,
    "5-7: Gold Flag": 207,
    "5-7: Level Clear": 317,
    "5-Castle: Green Star 1": 208,
    "5-Castle: Green Star 2": 209,
    "5-Castle: Green Star 3": 210,
    "5-Castle: Stamp": 211,
    "5-Castle: Gold Flag": 212,
    "5-Castle: Level Clear": 318,
    "5-A: Green Star": 213,
    "5-A: Chargin' Chucks Killed": 214,
    "5-A: Level Clear": 319,
    "5-B: Green Star": 215,
    "5-B: Fire Bros Killed": 216,
    "5-B: Level Clear": 320,
    "5-Captain Toad: Green Star 1": 217,
    "5-Captain Toad: Green Star 2": 218,
    "5-Captain Toad: Green Star 3": 219,
    "5-Captain Toad: Green Star 4": 220,
    "5-Captain Toad: Green Star 5": 221,
    "5-Captain Toad: Level Clear": 321,
    "5-Sprixie House: Stamp": 222,
    #World 6
    "6-1: Green Star 1": 223,
    "6-1: Green Star 2": 224,
    "6-1: Green Star 3": 225,
    "6-1: Stamp": 226,
    "6-1: Gold Flag": 227,
    "6-1: Level Clear": 322,
    "6-2: Green Star 1": 228,
    "6-2: Green Star 2": 229,
    "6-2: Green Star 3": 230,
    "6-2: Stamp": 231,
    "6-2: Gold Flag": 232,
    "6-2: Level Clear": 323,
    "6-3: Green Star 1": 233,
    "6-3: Green Star 2": 234,
    "6-3 Green Star 3": 235,
    "6-3: Stamp": 236,
    "6-3: Gold Flag": 237,
    "6-3: Level Clear": 324,
    "6-4: Green Star 1": 238,
    "6-4: Green Star 2": 239,
    "6-4: Green Star 3": 240,
    "6-4: Stamp": 241,
    "6-4: Gold Flag": 242,
    "6-4: Level Clear": 325,
    "6-5: Green Star 1": 243,
    "6-5: Green Star 2": 244,
    "6-5: Green Star 3": 245,
    "6-5: Stamp": 246,
    "6-5: Gold Flag": 247,
    "6-5: Level Clear": 326,
    "6-6: Green Star 1": 248,
    "6-6: Green Star 2": 249,
    "6-6: Green Star 3": 250,
    "6-6: Stamp": 251,
    "6-6: Gold Flag": 252,
    "6-6: Level Clear": 327,
    "6-7: Green Star 1": 253,
    "6-7: Green Star 2": 254,
    "6-7: Green Star 3": 255,
    "6-7: Stamp": 256,
    "6-7: Gold Flag": 257,
    "6-7: Level Clear": 328,
    "6-Tank: Green Star 1": 258,
    "6-Tank: Green Star 2": 259,
    "6-Tank: Green Star 3": 260,
    "6-Tank: Stamp": 261,
    "6-Tank: Gold Flag": 262,
    "6-Tank: Level Clear": 329,
    "6-A: Green Star": 263,
    "6-A: Prince Bully Killed": 264,
    "6-A: Level Clear": 330,
    "6-B: Green Star": 265,
    "6-B: Fire Bros Killed": 266,
    "6-B: Level Clear": 331,
    "6-C: Green Star": 267,
    "6-C: Motley Bossblob Killed": 268,
    "6-C: Level Clear": 332,
    "6-Mystery House: Green Star 1": 269,
    "6-Mystery House: Green Star 2": 270,
    "6-Mystery House: Green Star 3": 271,
    "6-Mystery House: Green Star 4": 272,
    "6-Mystery House: Green Star 5": 273,
    "6-Mystery House: Level Clear": 333,
    "6-Sprixie House: Stamp": 274,
    #World Castle (This is also the point where i forgot i had to add level clears)
    "Castle-1: Green Star 1": 334,
    "Castle-1: Green Star 2": 335,
    "Castle-1: Green Star 3": 336,
    "Castle-1: Stamp": 337,
    "Castle-1: Gold Flag": 338,
    "Castle-1: Level Clear": 339,
    "Castle-2: Green Star 1": 340,
    "Castle-2: Green Star 2": 341,
    "Castle-2: Green Star 3": 342,
    "Castle-2: Stamp": 343,
    "Castle-2: Gold Flag": 344,
    "Castle-2: Level Clear": 345,
    "Castle-3: Green Star 1": 346,
    "Castle-3: Green Star 2": 347,
    "Castle-3: Green Star 3": 348,
    "Castle-3: Stamp": 349,
    "Castle-3: Gold Flag": 350,
    "Castle-3: Level Clear": 351,
    "Castle-4: Green Star 1": 352,
    "Castle-4: Green Star 2": 353,
    "Castle-4: Green Star 3": 354,
    "Castle-4: Stamp": 355,
    "Castle-4: Gold Flag": 356,
    "Castle-4: Level Clear": 357,
    "Castle-5: Green Star 1": 358,
    "Castle-5: Green Star 2": 359,
    "Castle-5: Green Star 3": 360,
    "Castle-5: Stamp": 361,
    "Castle-5: Gold Flag": 362,
    "Castle-5: Level Clear": 363,
    "Castle-6: Green Star 1": 364,
    "Castle-6: Green Star 2": 365,
    "Castle-6: Green Star 3": 366,
    "Castle-6: Stamp": 367,
    "Castle-6: Gold Flag": 368,
    "Castle-6: Level Clear": 369,
    "Castle-7: Green Star 1": 370,
    "Castle-7: Green Star 2": 371,
    "Castle-7: Green Star 3": 372,
    "Castle-7: Stamp": 373,
    "Castle-7: Gold Flag": 374,
    "Castle-7: Level Clear": 375,
    "Castle-Castle: Green Star 1": 376,
    "Castle-Castle: Green Star 2": 377,
    "Castle-Castle: Green Star 3": 378,
    "Castle-Castle: Stamp": 379,
    "Castle-Castle: Gold Flag": 380,
    "Castle-Castle: Level Clear": 381,
    "Castle-A: Green Star": 382,
    "Castle-A: Brolder Killed": 383,
    "Castle-A: Level Complete": 384,
    "Castle-B: Green Star": 385,
    "Castle-B: Prince Bully Killed": 386,
    "Castle-B: Level Clear": 387,
    "Castle-C: Green Star": 388,
    "Castle-C: Fire Bros Killed": 389,
    "Castle-C: Level Clear": 390, 
    "Castle-Captain Toad: Green Star 1": 391,
    "Castle-Captain Toad: Green Star 2": 392,
    "Castle-Captain Toad: Green Star 3": 393,
    "Castle-Captain Toad: Green Star 4": 394,
    "Castle-Captain Toad: Green Star 5": 395,
    "Castle-Captain Toad: Level Clear": 396,
    "Castle-Sprixie: Stamp": 397,
    #World Bowser
    "Bowser-1: Green Star 1": 398,
    "Bowser-1: Green Star 2": 399,
    "Bowser-1: Green Star 3": 400,
    "Bowser-1: Stamp": 401,
    "Bowser-1: Gold Flag": 402,
    "Bowser-1: Level Clear": 403,
    "Bowser-2: Green Star 1": 404,
    "Bowser-2: Green Star 2": 405,
    "Bowser-2: Green Star 3": 406,
    "Bowser-2: Stamp": 407,
    "Bowser-2: Gold Flag": 408,
    "Bowser-2: Level Clear": 409,
    "Bowser-3: Green Star 1": 410,
    "Bowser-3: Green Star 2": 411,
    "Bowser-3: Green Star 3": 412,
    "Bowser-3: Stamp": 413,
    "Bowser-3: Gold Flag": 414,
    "Bowser-3: Level Clear": 415,
    "Bowser-4: Green Star 1": 416,
    "Bowser-4: Green Star 2": 417,
    "Bowser-4: Green Star 3": 418,
    "Bowser-4: Stamp": 419,
    "Bowser-4: Gold Flag": 420,
    "Bowser-4: Level Clear": 421,
    "Bowser-5: Green Star 1": 422,
    "Bowser-5: Green Star 2": 423,
    "Bowser-5: Green Star 3": 424,
    "Bowser-5: Stamp": 425,
    "Bowser-5: Gold Flag": 426,
    "Bowser-5: Level Clear": 427,
    "Bowser-6: Green Star 1": 428,
    "Bowser-6: Green Star 2": 429,
    "Bowser-6: Green Star 3": 430,
    "Bowser-6: Stamp": 431,
    "Bowser-6: Gold Flag": 432,
    "Bowser-6: Level Clear": 433,
    "Bowser-7: Green Star 1": 434,
    "Bowser-7: Green Star 2": 435,
    "Bowser-7 Green Star 3": 436,
    "Bowser-7 Stamp": 437,
    "Bowser-7: Gold Flag": 438,
    "Bowser-7: Level Clear": 439,
    "Bowser-Train: Green Star 1": 440,
    "Bowser-Train: Green Star 2": 441,
    "Bowser-Train: Green Star 3": 442,
    "Bowser-Train: Stamp": 443,
    "Bowser-Train: Gold Flag": 444,
    "Bowser-Train: Level Clear": 445,
    "Bowser-Castle: Green Star 1": 446,
    "Bowser-Castle: Green Star 2": 447,
    "Bowser-Castle: Green Star 3": 448,
    "Bowser-Castle: Stamp": 449,
    "Bowser-Castle: Gold Flag": 450,
    "Bowser-Castle: Level Clear": 451,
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
    "Bowser-Mystery House: Green Star 1": 461,
    "Bowser-Mystery House: Green Star 2": 462,
    "Bowser-Mystery House: Green Star 3": 463,
    "Bowser-Mystery House: Green Star 4": 464,
    "Bowser-Mystery House: Green Star 5": 465,
    "Bowser-Mystery House: Green Star 6": 466,
    "Bowser-Mystery House: Green Star 7": 467,
    "Bowser-Mystery House: Green Star 8": 468,
    "Bowser-Mystery House: Green Star 9": 469,
    "Bowser-Mystery House: Green Star 10": 470,
    "Bowser-Mystery House: Level Clear": 471,
    "Bowser-Sprixie House: Stamp": 472,
    #World Star
    "Star-1: Green Star 1": 473,
    "Star-1: Green Star 2": 474,
    "Star-1: Green Star 3": 475,
    "Star-1: Stamp": 476,
    "Star-1: Gold Flag": 477,
    "Star-1: Level Clear": 478,
    "Star-2: Green Star 1": 479,
    "Star-2: Green Star 2": 480,
    "Star-2: Green Star 3": 481,
    "Star-2: Stamp": 482,
    "Star-2: Gold Flag": 483,
    "Star-2: Level Clear": 484,
    "Star-3: Green Star 1": 485,
    "Star-3: Green Star 2": 486,
    "Star-3: Green Star 3": 487,
    "Star-3: Stamp": 488,
    "Star-3: Gold Flag": 489,
    "Star-3: Level Clear": 490,
    "Star-4: Green Star 1": 491,
    "Star-4: Green Star 2": 492,
    "Star-4: Green Star 3": 493,
    "Star-4: Stamp": 494,
    "Star-4: Gold Flag": 495,
    "Star-4: Level Clear": 496,
    "Star-5: Green Star 1": 497,
    "Star-5: Green Star 2": 498,
    "Star-5: Green Star 3": 499,
    "Star-5: Stamp": 500,
    "Star-5: Gold Flag": 501,
    "Star-5: Level Clear": 502,
    "Star-6: Green Star 1": 503,
    "Star-6: Green Star 2": 504,
    "Star-6: Green Star 3": 505,
    "Star-6: Stamp": 506,
    "Star-6: Gold Flag": 507,
    "Star-6: Level Clear": 508,
    "Star-7: Green Star 1": 509,
    "Star-7: Green Star 2": 510,
    "Star-7: Green Star 3": 511,
    "Star-7: Stamp": 512,
    "Star-7: Gold Flag": 513,
    "Star-7: Level Clear": 514,
    "Star-8: Green Star 1": 515,
    "Star-8: Green Star 2": 516,
    "Star-8: Green Star 3": 517,
    "Star-8: Stamp": 518,
    "Star-8: Gold Flag": 519,
    "Star-8: Level Clear": 520,
    "Star-9: Green Star 1": 521,
    "Star-9: Green Star 2": 522,
    "Star-9: Green Star 3": 523,
    "Star-9: Stamp": 524,
    "Star-9: Gold Flag": 525,
    "Star-9: Level Clear": 526,
    "Star-Captain Toad: Green Star 1": 527,
    "Star-Captain Toad: Green Star 2": 528,
    "Star-Captain Toad: Green Star 3": 529,
    "Star-Captain Toad: Green Star 4": 530,
    "Star-Captain Toad: Green Star 5": 531,
    "Star-Captain Toad: Level Clear": 532,
    "Star-Sprixie House: Stamp": 533,
    #World Mushroom
    "Mushroom-1: Green Star 1": 534,
    "Mushroom-1: Green Star 2": 535,
    "Mushroom-1: Green Star 3": 536,
    "Mushroom-1: Stamp": 537,
    "Mushroom-1: Gold Flag": 538,
    "Mushroom-1: Level Clear": 539,
    "Mushroom-2: Green Star 1": 540,
    "Mushroom-2: Green Star 2": 541,
    "Mushroom-2: Green Star 3": 542,
    "Mushroom-2: Stamp": 543,
    "Mushroom-2: Gold Flag": 544,
    "Mushroom-2: Level Clear": 545,
    "Mushroom-3: Green Star 1": 546,
    "Mushroom-3: Green Star 2": 547,
    "Mushroom-3: Green Star 3": 548,
    "Mushroom-3: Stamp": 549,
    "Mushroom-3: Gold Flag": 550,
    "Mushroom-3: Level Clear": 551,
    "Mushroom-4: Green Star 1": 552,
    "Mushroom-4: Green Star 2": 553,
    "Mushroom-4: Green Star 3": 554,
    "Mushroom-4: Stamp": 555,
    "Mushroom-4: Gold Flag": 556,
    "Mushroom-4: Level Clear": 557,
    "Mushroom-5: Green Star 1": 558,
    "Mushroom-5: Green Star 2": 559,
    "Mushroom-5: Green Star 3": 560,
    "Mushroom-5: Stamp": 561,
    "Mushroom-5: Gold Flag": 562,
    "Mushroom-5: Level Clear": 563,
    "Mushroom-6: Green Star 1": 564,
    "Mushroom-6: Green Star 2": 565,
    "Mushroom-6: Green Star 3": 566,
    "Mushroom-6: Stamp": 567,
    "Mushroom-6: Gold Flag": 568,
    "Mushroom-6: Level Clear": 569,
    "Mushroom-7: Green Star 1": 570,
    "Mushroom-7: Green Star 2": 571,
    "Mushroom-7: Green Star 3": 572,
    "Mushroom-7: Stamp": 573,
    "Mushroom-7: Gold Flag": 574,
    "Mushroom-7: Level Clear": 575,
    "Mushroom-Mystery House: Green Star 1": 576,
    "Mushroom-Mystery House: Green Star 2": 577,
    "Mushroom-Mystery House: Green Star 3": 578,
    "Mushroom-Mystery House: Green Star 4": 579,
    "Mushroom-Mystery House: Green Star 5": 580,
    "Mushroom-Mystery House: Green Star 6": 581,
    "Mushroom-Mystery House: Green Star 7": 582,
    "Mushroom-Mystery House: Green Star 8": 583,
    "Mushroom-Mystery House: Green Star 9": 584,
    "Mushroom-Mystery House: Green Star 10": 585,
    "Mushroom-Mystery House: Level Clear": 586,
    #World Flower
    "Flower-1: Green Star 1": 587,
    "Flower-1: Green Star 2": 588,
    "Flower-1: Green Star 3": 589,
    "Flower-1: Stamp": 590,
    "Flower-1: Gold Flag": 591,
    "Flower-1: Level Clear": 592,
    "Flower-2: Green Star 1": 593,
    "Flower-2: Green Star 2": 594,
    "Flower-2: Green Star 3": 595,
    "Flower-2: Stamp": 596,
    "Flower-2: Gold Flag": 597,
    "Flower-2: Level Clear": 598,
    "Flower-3: Green Star 1": 599,
    "Flower-3: Green Star 2": 600,
    "Flower-3: Green Star 3": 601,
    "Flower-3: Stamp": 602,
    "Flower-3: Gold Flag": 603,
    "Flower-3: Level Clear": 604,
    "Flower-4: Green Star 1": 605,
    "Flower-4: Green Star 2": 606,
    "Flower-4: Green Star 3": 607,
    "Flower-4: Stamp": 608,
    "Flower-4: Gold Flag": 609,
    "Flower-4: Level Clear": 610,
    "Flower-5: Green Star 1": 611,
    "Flower-5: Green Star 2": 612,
    "Flower-5: Green Star 3": 613,
    "Flower-5: Stamp": 614,
    "Flower-5: Gold Flag": 615,
    "Flower-5: Level Clear": 616,
    "Flower-6: Green Star 1": 617,
    "Flower-6: Green Star 2": 618,
    "Flower-6: Green Star 3": 619,
    "Flower-6: Stamp": 620,
    "Flower-6: Gold Flag": 621,
    "Flower-6: Level Clear": 622,
    "Flower-7: Green Star 1": 623,
    "Flower-7: Green Star 2": 624,
    "Flower-7: Green Star 3": 625,
    "Flower-7: Stamp": 626,
    "Flower-7: Gold Flag": 627,
    "Flower-7: Level Clear": 628,
    "Flower-8: Green Star 1": 629,
    "Flower-8: Green Star 2": 630,
    "Flower-8: Green Star 3": 631,
    "Flower-8: Stamp": 632,
    "Flower-8: Gold Flag": 633,
    "Flower-8: Level Clear": 634,
    "Flower-9: Green Star 1": 635,
    "Flower-9: Green Star 2": 636,
    "Flower-9: Green Star 3": 637,
    "Flower-9: Stamp": 638,
    "Flower-9: Gold Flag": 639,
    "Flower-9: Level Clear": 640,
    "Flower-10: Green Star 1": 641,
    "Flower-10: Green Star 2": 642,
    "Flower-10: Green Star 3": 643,
    "Flower-10: Stamp": 644,
    "Flower-10: Gold Flag": 645,
    "Flower-10: Level Clear": 646,
    "Flower-11: Green Star 1": 647,
    "Flower-11: Green Star 2": 648,
    "Flower-11: Green Star 3": 649,
    "Flower-11: Stamp": 650,
    "Flower-11: Gold Flag": 651,
    "Flower-11: Level Clear": 652,
    "Flower-12: Green Star 1": 653,
    "Flower-12: Green Star 2": 654,
    "Flower-12: Green Star 3": 655,
    "Flower-12: Stamp": 656,
    "Flower-12: Boom Boom Killed": 657,
    "Flower-12: Pom Pom Killed": 658,
    "Flower-12: Boss Brolder Killed": 659,
    "Flower-12: King Kathunk Killed": 660,
    "Flower-12: Hisstrocrats Killed": 661,
    "Flower-12: Motley Bossblob Killed": 662,
    "Flower-12: Level Clear": 663,
    #World Crown
    "Crown-Sprixie House: Stamp": 664,
    "Crown-Captain Toad: Green Star 1": 665,
    "Crown-Captain Toad: Green Star 2": 666,
    "Crown-Captain Toad: Green Star 3": 667,
    "Crown-Captain Toad: Green Star 4": 668,
    "Crown-Captain Toad: Green Star 5": 669,
    "Crown-Captain Toad: Level Clear": 670,
    "Crown-Mystery House: Green Star 1": 671,
    "Crown-Mystery House: Green Star 2": 672,
    "Crown-Mystery House: Green Star 3": 673,
    "Crown-Mystery House: Green Star 4": 674,
    "Crown-Mystery House: Green Star 5": 675,
    "Crown-Mystery House: Green Star 6": 676,
    "Crown-Mystery House: Green Star 7": 677,
    "Crown-Mystery House: Green Star 8": 678,
    "Crown-Mystery House: Green Star 9": 679,
    "Crown-Mystery House: Green Star 10": 680,
    "Crown-Mystery House: Green Star 11": 681,
    "Crown-Mystery House: Green Star 12": 682,
    "Crown-Mystery House: Green Star 13": 683,
    "Crown-Mystery House: Green Star 14": 684,
    "Crown-Mystery House: Green Star 15": 685,
    "Crown-Mystery House: Green Star 16": 686,
    "Crown-Mystery House: Green Star 17": 687,
    "Crown-Mystery House: Green Star 18": 688,
    "Crown-Mystery House: Green Star 19": 689,
    "Crown-Mystery House: Green Star 20": 690,
    "Crown-Mystery House: Green Star 21": 691,
    "Crown-Mystery House: Green Star 22": 692,
    "Crown-Mystery House: Green Star 23": 693,
    "Crown-Mystery House: Green Star 24": 694,
    "Crown-Mystery House: Green Star 25": 695,
    "Crown-Mystery House: Green Star 26": 696,
    "Crown-Mystery House: Green Star 27": 697,
    "Crown-Mystery House: Green Star 28": 698,
    "Crown-Mystery House: Green Star 29": 699,
    "Crown-Mystery House: Green Star 30": 700,
    "Crown-Mystery House: Level Clear": 701,
    "Crown-Crown (CHAMPIONS ROAD): Green Star 1": 702,
    "Crown-Crown (CHAMPIONS ROAD): Green Star 2": 703,
    "Crown-Crown (CHAMPIONS ROAD): Green Star 3": 704,
    "Crown-Crown (CHAMPIONS ROAD): Stamp": 705,
    "Crown-Crown (CHAMPIONS ROAD): Gold Flag": 706,
    "Crown-Crown (CHAMPIONS ROAD): Level Clear": 707
}

class SM3DWLocation(Location):
    game = "Super Mario 3D World"

def get_location_names_with_ids(location_names: list[str]) -> dict[str, int]:
    return {location_name: LOCATION_NAME_TO_ID[location_name] for location_name in location_names} 

def create_all_locations(world: SM3DWWorld) -> None:
    create_regular_locations(world)
    create_events(world)

def create_regular_locations(world: SM3DWWorld) -> None:

    world_map = world.get_region("World Map")

    world_1 = world.get_region("World 1")
    world_2 = world.get_region("World 2")
    world_3 = world.get_region("World 3")
    world_4 = world.get_region("World 4")
    world_5 = world.get_region("World 5")
    world_6 = world.get_region("World 6")
    world_castle = world.get_region("World Castle")
    world_bowser = world.get_region("World Bowser")
    world_star = world.get_region("World Star")
    world_mushroom = world.get_region("World Mushroom")
    world_flower = world.get_region("World Flower")
    world_crown = world.get_region("World Crown")
    world_1_golden_flags = world.get_region("World 1 Golden Flags")
    world_2_golden_flags = world.get_region("World 2 Golden Flags")
    world_3_golden_flags = world.get_region("World 3 Golden Flags")
    world_4_golden_flags = world.get_region("World 4 Golden Flags")
    world_5_golden_flags = world.get_region("World 5 Golden Flags")
    world_6_golden_flags = world.get_region("World 6 Golden Flags")
    world_castle_golden_flags = world.get_region("World Castle Golden Flags")
    world_bowser_golden_flags = world.get_region("World Bowser Golden Flags")
    world_star_golden_flags = world.get_region("World Star Golden Flags")
    world_mushroom_golden_flags = world.get_region("World Mushroom Golden Flags")
    world_flower_golden_flags = world.get_region("World Flower Golden Flags")
    world_crown_golden_flags = world.get_region("World Crown Golden Flags")
    world_1_bosses = world.get_region("World 1 Bosses")
    world_2_bosses = world.get_region("World 2 Bosses")
    world_3_bosses = world.get_region("World 3 Bosses")
    world_4_bosses = world.get_region("World 4 Bosses")
    world_5_bosses = world.get_region("World 5 Bosses")
    world_6_bosses = world.get_region("World 6 Bosses")
    world_castle_bosses = world.get_region("World Castle Bosses")
    world_bowser_bosses = world.get_region("World Bowser Bosses")
    world_star_bosses = world.get_region("World Star Bosses")
    world_mushroom_bosses = world.get_region("World Mushroom Bosses")
    world_flower_bosses = world.get_region("World Flower Bosses")
    world_crown_bosses = world.get_region("World Crown Bosses")


    if world.option.randomize_worlds and world.option.goal.value == world.option.world_1 :
        
        world_1_green_stars = get_location_names_with_ids([f"1-{lv + 1}: Green Star {i + 1}" for lv in range(10) for i in range(3)]) 
        world_1_stamps = get_location_names_with_ids([f"1-{lv + 1}: Stamp" for lv in range(10)])
        world_1_level_clears = get_location_names_with_ids([f"1-{lv + 1}: Level Clear" for lv in range(10)])

        world_1_captain_toad_green_stars = get_location_names_with_ids([f"1-Captain Toad: Green Star {i}" for i in range(5)])
        
        world_1_a_green_star = get_location_names_with_ids(["1-A: Green Star"])
        
        world_1_castle_green_stars = get_location_names_with_ids([f"1-Castle: Green Star {i}" for i in range(3)])
        world_1_castle_stamp = get_location_names_with_ids(["1-Castle: Stamp"])
        
        world_1_special_levels_level_clears = get_location_names_with_ids([f"1-{lv}: Level Clear" for lv in ["Castle", "Captain Toad", "A"]])

        world_1.add_locations(world_1_green_stars, SM3DWLocation)
        world_1.add_locations(world_1_stamps, SM3DWLocation)
        world_1.add_locations(world_1_level_clears, SM3DWLocation)
        world_1.add_locations(world_1_captain_toad_green_stars, SM3DWLocation)
        world_1.add_locations(world_1_a_green_star, SM3DWLocation)
        world_1.add_locations(world_1_castle_green_stars, SM3DWLocation)
        world_1.add_locations(world_1_castle_stamp, SM3DWLocation)
        world_1.add_locations(world_1_special_levels_level_clears, SM3DWLocation)


    if world.option.randomize_worlds and world.option.goal.value == (Goal.option_world_1, Goal.option_world_4) :
    

    
    

def create_events(world: SM3DWWorld) -> None:
    #Make it so when you beat a level, it unlocks the next level in the world. This is done by creating an event for each level that unlocks the next level.
    world_1 = world.get_region("World 1")