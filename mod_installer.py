"""
MIT License

Copyright (c) 2026 Lucas Pottier

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""

import os
import shutil
import sys
from zipfile import Path, ZipFile, is_zipfile

"""
Path used for all file operations.
The script is meant to live in the game's "Data" directory
and only know about this directory.
"""
DATA_PATH = os.path.dirname(__file__) + os.sep

err = ""
warn = []

def error(msg: str) -> None:
        print("=== ERROR ===\n" + msg)

def warning(msg: str) -> None:
        print("== WARNING ==\n" + msg)

CAR_FILENAME = 0
CAR_PICTURES = 1
CAR_BLACK_SPELLING = 2
car_table = {
        "France0": ["carpallas2", "TN_Pallas", "_Grise"],
        "France1": ["CarFroger", "TN_Frogger", "_Noire"],
        "France2": ["carmirage2", "TN_Mirage", "_Grise"],
        "Germany0": ["carhunter2", "TN_Hunter", "_Grise"],
        "Germany1": ["carbug2", "TN_Bug", "_Noire"],
        "Germany2": ["carwundercar2", "TN_Wunder", "_Grise"],
        "England0": ["carsilverclub2", "TN_Silver", "_Noire"],
        "England1": ["carpeps2", "TN_Peps", "_Grise"],
        "England2": ["carspeeder2", "TN_Speeder", "_Noire"],
        "USA0": ["CarChevelle", "TN_Bison", "_Noir"],
        "USA1": ["carnimble2", "TN_Nimble", "_Grise"],
        "USA2": ["carthunderfox2", "TN_Fox", "_Noire"]
}
num_to_picsuffix = ["_Orange", "_Bleue", "_Verte", "_Rouge", "_Noire", "_Jaune", "_Rose", "_Blanche"]
num_to_type = ["Heavy", "Light", "Sport"]


LEVEL_MAX_NAMELEN = 19
LEVEL_FILENAME = 0
LEVEL_NAMELINE = 1
LEVEL_DESCLINE = 2
LEVEL_PICTURES = 3
level_table = {
        "FranceA1": ["FrBistroNightRace", "82", "128", "TN_FrBistroNight"],
        "FranceA2": ["FrBistroPool", "83", "129", "TN_FrBistroPool"],
        "FranceA3": ["FrBistroBabyFoot", "84", "130", "TN_FrBaby"],
        "FranceA4": ["FrBistroDeathMatch", "85", "131", "TN_FrSumo"],
        "FranceA5": ["FrBistroDayRace", "86", "132", "TN_FrBistroRace"],
        "FranceB1": ["FRA_Musee_Cops", "87", "133", "TN_FrMuseeCops"],
        "FranceB2": ["FRA_Musee_Duel", "88", "134", "TN_FrMuseeDuel"],
        "FranceB3": ["FRA_Musee_FreeRide", "89", "135", "TN_FrMuseeFree"],
        "FranceB4": ["FRA_Musee_Bowling", "90", "136", "TN_FrMuseeBowling"],
        "FranceB5": ["FRA_Musee_Weakest", "91", "137", "TN_FrMuseeWeakest"],
        "GermanyA1": ["GerBalCroquet2", "102", "148", "TN_Ge_BalCroquet"],
        "GermanyA2": ["GerBalBowling", "103", "149", "TN_GeBowling"],
        "GermanyA3": ["GerBalCleanTable", "104", "150", "TN_Ge_BalClean"],
        "GermanyA4": ["GerBalRace", "105", "151", "TN_Ge_BalRace"],
        "GermanyA5": ["GerBalWeakest", "106", "152", "TN_Ge_BalWeak"],
        "GermanyB1": ["GER_Remp_Croquet2", "107", "153", "TN_Ge_RempCroquet"],
        "GermanyB2": ["GER_Remp_Race", "108", "154", "TN_Ge_RempRace"],
        "GermanyB3": ["GER_Remp_Escape", "109", "155", "TN_Ge_RempEscape"],
        "GermanyB4": ["GER_Remp_clock", "110", "156", "TN_Ge_RempClock"],
        "GermanyB5": ["GER_Remp_Weakest", "111", "157", "TN_Ge_RempWeak"],
        "EnglandA1": ["UkMiniGolfJump", "92", "138", "TN_UkGolfHole"],
        "EnglandA2": ["UkMiniGolfGolf", "93", "139", "TN_UkGolfgolf"],
        "EnglandA3": ["UkMiniGolfRace", "94", "140", "TN_UkGolfRace"],
        "EnglandA4": ["UkMiniGolfKeepAway", "95", "141", "TN_UkGolfKeep"],
        "EnglandA5": ["FrArenaRace", "96", "142", "TN_MyBalons"],
        "EnglandB1": ["UKStairsBobsleigh", "97", "143", "TN_UkStairsBob"],
        "EnglandB2": ["UkStairsDownhill", "98", "144", "TN_UkStairsDown"],
        "EnglandB3": ["UkStairsSaut", "99", "145", "TN_UkStairsJump"],
        "EnglandB4": ["UKStairsSpecial", "100", "146", "TN_UkStairsSpecial"],
        "EnglandB5": ["UkStairsGetCandies", "101", "147", "TN_UkStairsCandies"],
        "USAA1": ["USToyShoot", "112", "158", "TN_US_ToyClean"],
        "USAA2": ["USToyGetCandies", "113", "159", "TN_US_ToyCandy"],
        "USAA3": ["USToySlipery", "114", "160", "TN_US_ToySlipery"],
        "USAA4": ["USToyRace", "115", "161", "TN_US_ToyRace"],
        "USAA5": ["USToyClock", "116", "162", "TN_US_ToyClock"],
        "USAB1": ["UsToitsBobsleigh", "117", "163", "TN_US_Roofs_Bob"],
        "USAB2": ["UsToitsDownHill", "118", "164", "TN_US_RoofsDownhill"],
        "USAB3": ["USToitsDeathMatch", "119", "165", "TN_US_RoofsDM"],
        "USAB4": ["USToitsSpirit", "120", "166", "TN_US_RoofsSlalom"],
        "USAB5": ["USToitsSlipery", "121", "167", "TN_US_RoofsSlipery"],
        "AntarticaA1": ["ANT_WaterEscape", "122", "168", "TN_AntWater"],
        "AntarticaA2": ["ANT_Race", "123", "169", "Tn_AntRace"],
        "AntarticaA3": ["ANT_Hockey", "124", "170", "TN_AntHockey"],
        "AntarticaB1": ["ANT_Bowling", "125", "171", "Tn_AntBowling"],
        "AntarticaB2": ["ANT_WeakestLink", "126", "172", "TN_AntWeakest"],
        "AntarticaB3": ["ANT_Bobsleigh", "127", "173", "TN_AntBob"]
        }
icon_table = {
        "bowling": "Menu_Challenge_Bowling",
        "carball": "Menu_Challenge_Foot",
        "chase": "Menu_Challenge_Cops",
        "cleanarea": "Menu_Challenge_Clean",
        "deathmatch": "Menu_Challenge_DM",
        "downhill": "Menu_Challenge_Bobsleigh",
        "duel": "Menu_Challenge_Duel",
        "freeride": "Menu_Challenge_Free",
        "getthecandies": "Menu_Challenge_Candies",
        "golf": "Menu_Challenge_Golf",
        "keepaway": "Menu_Challenge_Balls",
        "jump": "Menu_Challenge_Jump",
        "race": "Menu_Challenge_RaceLight",
        "slalom": "Menu_Challenge_Slalom",
        "slipperyslope": "Menu_Challenge_Slippery",
        "snooker": "Menu_Challenge_Billiards",
        "treasurehunt": "Menu_Challenge_Baloons",
        "waterescape": "Menu_Challenge_Water",
        "weakestlink": "Menu_Challenge_Link",
        }


valid_files = {
        # all mod files that can be extracted
        "Bin/Descriptors/": ['.ini'],
        "Bin/Levels/": ['.dam', '.gra', '.ini'],
        "Bin/settings/": ['.csv', '.ini'],
        "Bin/universes/": ['.ini'],
        "Gfx/Anims/Materials/": ['.lda'],
        "Gfx/Anims/Objects/": ['.lda'],
        "Gfx/Lightmaps/": ['.dds', '.ldl'],
        "Gfx/models/Anims/": ['.lda'],
        "Gfx/models/Collision/": ['.ldo'],
        "Gfx/models/Geometry/": ['.ldo'],
        "Gfx/models/Materials/": ['.lda', '.ldm'],
        "Gfx/models/Particles/": ['.ldp'],
        "Graph/hud/in/": ['.png'],
        "Graph/hud/off/": ['.dds', '.png'],
        "Graph/maps/High/": ['.dds', '.png']
        }
misc_level_files = [
        "Bin/Descriptors/",
        "Gfx/Anims/Materials/",
        "Gfx/Anims/Objects/",
        "Gfx/models/Anims/",
        "Gfx/models/Collision/",
        "Gfx/models/Materials/",
        "Gfx/models/Particles/",
        "Graph/hud/in/",
        "Graph/maps/High/"
]
level_settings_files = [
        "Championship.ini",
        "MadTracks_GAME_Spanish_v2.csv",
        "MadTracks_GAME_Simplified_Chinese.csv",
        "MadTracks_GAME_Russian.csv",
        "MadTracks_GAME_Polish.csv",
        "MadTracks_GAME_Korean_v2.csv",
        "MadTracks_GAME_Japanese_v2.csv",
        "MadTracks_GAME_Italian_v2.csv",
        "MadTracks_GAME_German_v2.csv",
        "MadTracks_GAME_French_v2.csv",
        "MadTracks_GAME_English.csv",
        "MadTracks_GAME_Chinese_v2.csv",
        "MadTracks_GAME_Dutch_v2.csv",
        # FIXME different CSV delimiter
        #"MadTracks_GAME_Portuguese_v2.csv"
        ]

def open_archive(filename: str) -> ZipFile:
        global err
        """ Checks archive existence and integrity before opening. """
        filepath = DATA_PATH + filename
        if not is_zipfile(filepath):
                err = "Archive \"{}\" isn't a valid zip file.".format(filename)
                return None
        modfile = ZipFile(filepath, 'r')
        badfile = modfile.testzip()
        if badfile:
                modfile.close()
                err = "Bad file {} in archive {}.".format(badfile, filename)
                return None
        return modfile


def extract_file(archive: ZipFile, file: str, _as_: str = "") -> str:
        """
        Extracts a game file from a zip archive.
        Optionally replace the file basename without extension after extracting.
        """
        try:
                filepath = archive.extract(file, path=DATA_PATH)
        except:
                # failed to extract
                return None
        if _as_ != "":
                path, name = os.path.split(filepath)
                ext = '.' + name.split('.')[1]
                new_filepath = os.path.join(path, _as_ + ext)
                try:
                        os.rename(filepath, new_filepath)
                except:
                        os.remove(new_filepath)
                        os.rename(filepath, new_filepath)
                return new_filepath
        return filepath


def install_car(modfile: ZipFile, car_index: str) -> bool:
        """ Returns False on an error after starting the file extraction. """
        global err
        global warn
        target_car_filename = car_table[car_index][CAR_FILENAME]
        print("Installing mod {} as car {}... ".format(
                                os.path.basename(modfile.filename),
                                car_index), end="")

        ret = True # no files extracted yet
        # check car settings file
        settings_dir = Path(modfile, "Bin/settings/")
        settings_files = []
        if not settings_dir.exists() or not settings_dir.is_dir():
                err = "Missing {} folder.".format(settings_dir.at)
                return ret
        for file in settings_dir.iterdir():
                if file.suffix.lower() not in valid_files["Bin/settings/"]:
                        err = "Unknown extension {} in {}.".format(file.suffix, settings_dir.at)
                        return ret
                settings_files.append(file.at)
        if len(settings_files) != 1:
                err = "Exactly 1 files expected in {}: .ini".format(settings_dir.at)
                return ret
        # check model files
        models_dir = Path(modfile, "Gfx/models/Geometry/")
        model_files = []
        if not models_dir.exists() or not models_dir.is_dir():
                err = "Missing {} folder.".format(models_dir.at)
                return ret
        for file in models_dir.iterdir():
                if file.suffix.lower() not in valid_files["Gfx/models/Geometry/"]:
                        err = "Unknown extension {} in {}.".format(file.suffix, models_dir.at)
                        return ret
                model_files.append(file.at)
        if len(model_files) not in [1, 8]:
                err = "Exactly 1 or 8 files expected in {}: .ldo".format(models_dir.at)
                return ret
        single = False # only one model present in the mod, to be duplicated for each team
        if len(model_files) == 1:
                single = True
                # duplicate model for each team
                for i in range(7):
                        model_files.append(model_files[0])
        # check texture files
        textures_dir = Path(modfile, "Graph/maps/High/")
        texture_files = []
        if not textures_dir.exists() or not textures_dir.is_dir():
                err = "Missing {} folder.".format(textures_dir.at)
                return ret
        for file in textures_dir.iterdir():
                if file.suffix.lower() not in valid_files["Graph/maps/High/"]:
                        err = "Unknown extension {} in {}.".format(file.suffix, textures_dir.at)
                        return ret
                texture_files.append(file.at)
        # check optional preview pictures
        pictures_dir = Path(modfile, "Graph/hud/off/")
        picture_files = [None, None, None, None, None, None, None, None]
        if pictures_dir.exists() and pictures_dir.is_dir():
                for file in pictures_dir.iterdir():
                        if file.suffix.lower() not in valid_files["Graph/hud/off/"]:
                                err = "Unknown extension {} in {}".format(file.suffix, pictures_dir.at)
                                return ret
                        if single == True:
                                # there should be only one preview picture
                                picture_files[0] = file.at
                                continue
                        pic_num = file.stem[-1]
                        if pic_num not in ['1', '2', '3', '4', '5', '6', '7', '8']:
                                warn.append("Preview picture filenames should end with 1, 2 ... 8 (team numbers).\nSkipped {}".format(file.at))
                        else:
                                picture_files[int(pic_num)-1] = file.at
                if single:
                        # duplicate preview picture for each team
                        for i in range(1, 8):
                                picture_files[i] = picture_files[0]

        # get model filenames in case we need to duplicate a single model
        model_filenames = [None, None, None, None, None, None, None, None]
        with modfile.open(settings_files[0], 'r') as settings:
                target = False
                for line in settings:
                        if b'cartype' in line.lower():
                                try:
                                        mod_car_type = line.split(b'=')[1].strip()
                                        mod_car_type = mod_car_type.split(b'//')[0].strip()
                                except:
                                        warn.append("Invalid car type in car .ini file.")
                                else:
                                        if mod_car_type not in [b'0', b'1', b'2']:
                                                warn.append("Mod car type should be 0 (Heavy type), 1 (Light type) or 2 (Sport type)")
                                                continue
                                        mod_car_type = int(mod_car_type)
                                        idx_car_type = int(car_index[-1])
                                        if mod_car_type != idx_car_type:
                                                warn.append("Replaced a {} car with a {} car.".format(
                                                        num_to_type[idx_car_type], num_to_type[mod_car_type]))
                        if target == True and b'name' in line.lower():
                                dcd_line = line.decode('utf-8')
                                num = dcd_line.split('=')[0].strip()[-1]
                                if num not in ['1', '2', '3', '4', '5', '6', '7', '8']:
                                        err = "Mesh numbers in car .ini settings should end with 1, 2 ... 8 (team numbers)"
                                        return ret
                                filename = dcd_line.split('"', 2)[1]
                                filename = filename.split('/')[-1]
                                filename = filename.split('.')[0]
                                model_filenames[int(num)-1] = filename
                        if b'[' in line:
                                if b'mesh' in line.lower():
                                        # we are in our model section
                                        target = True
                                else:
                                        target = False

        ret = False # files are being extracted now
        extract_file(modfile, settings_files[0], target_car_filename)
        for i in range(len(model_files)):
                file = model_files[i]
                if single:
                        # rename to match filenames in settings files
                        extract_file(modfile, file, model_filenames[i])
                else:
                        # don't rename as we can't tell which model is which team
                        extract_file(modfile, file)
        for file in texture_files:
                extract_file(modfile, file)
        for num in range(len(picture_files)):
                target_picture_name = car_table[car_index][CAR_PICTURES]
                if num == 4:
                        # black color spelling is very inconsistent
                        target_picture_name += car_table[car_index][CAR_BLACK_SPELLING]
                else:
                        target_picture_name += num_to_picsuffix[num]
                file = picture_files[num]
                if file:
                        extract_file(modfile, file, target_picture_name)
        return True


def install_level(modfile: ZipFile, level_index: str) -> bool:
        """ Returns False on an error after starting the file extraction. """
        global err
        global warn
        target_level_filename = level_table[level_index][LEVEL_FILENAME]
        print("Installing mod {} as level {}... ".format(
                                os.path.basename(modfile.filename),
                                level_index), end="")

        ret = True # no files extracted yet
        # check main files
        levels_dir = Path(modfile, "Bin/Levels/")
        level_files = []
        if not levels_dir.exists() or not levels_dir.is_dir():
                err = "Missing {} folder.".format(levels_dir.at)
                return ret
        level_filename = None
        for file in levels_dir.iterdir():
                if file.suffix.lower() not in valid_files["Bin/Levels/"]:
                        err = "Unknown extension {} in {}.".format(file.suffix, levels_dir.at)
                        return ret
                if not level_filename:
                        level_filename = file.stem
                elif file.stem != level_filename:
                        err = "Mod level filename differs across files."
                        return ret
                level_files.append(file.at)
        if len(level_files) != 3:
                err = "Exactly 3 files expected in {}: .dam, .gra, .ini".format(levels_dir.at)
                return ret
        # check optional lightmap files
        lightmaps_dir = Path(modfile, "Gfx/Lightmaps/")
        lightmap_files = []
        if lightmaps_dir.exists() and lightmaps_dir.is_dir():
                for file in lightmaps_dir.iterdir():
                        if file.suffix.lower() not in valid_files["Gfx/Lightmaps/"]:
                                err = "Unknown extension {} in {}.".format(file.suffix, lightmaps_dir.at)
                                return ret
                        if file.suffix.lower() == '.dds' and file.stem != level_filename + "_lgt0000":
                                err = "Mod level filename differs across files."
                                return ret
                        elif file.suffix.lower() == '.ldl' and file.stem != level_filename:
                                err = "Mod level filename differs across files."
                                return ret
                        lightmap_files.append(file.at)
                if len(lightmap_files) != 2:
                        err = "Exactly 2 files expected in {}: .dds, .ldl".format(lightmaps_dir.at)
                        return ret
        # check optional preview pictures
        pictures_dir = Path(modfile, "Graph/hud/off/")
        picture_files = [None, None, None]
        if pictures_dir.exists() and pictures_dir.is_dir():
                for file in pictures_dir.iterdir():
                        if file.suffix.lower() not in valid_files["Graph/hud/off/"]:
                                err = "Unknown extension {} in {}".format(file.suffix, pictures_dir.at)
                                return ret
                        pic_num = file.stem[-1]
                        if pic_num not in ['1', '2', '3']:
                                warn.append("Preview picture filenames should end with 1, 2 or 3.\nSkipped {}".format(file.at))
                        else:
                                picture_files[int(pic_num)-1] = file.at
        # check custom assets
        asset_files = []
        for folder in misc_level_files:
                path = Path(modfile, folder)
                if path.exists() and path.is_dir():
                        for file in path.iterdir():
                                if file.suffix.lower() not in valid_files[folder]:
                                        err = "Unknown extension {} in {}.".format(file.suffix, path.at)
                                        return ret
                                asset_files.append(file.at)

        ret = False # files are being extracted now
        for file in level_files:
                extract_file(modfile, file, target_level_filename)
        for file in lightmap_files:
                if file.endswith(".dds"):
                        extract_file(modfile, file, target_level_filename + "_lgt0000")
                else:
                        extract_file(modfile, file, target_level_filename)
        for file in asset_files:
                extract_file(modfile, file)
        for num in range(len(picture_files)):
                # original level picture filenames are inconsistent
                target_picture_name = level_table[level_index][LEVEL_PICTURES] + str(num+1)
                if level_index == "USAB1" and num == 1:
                        target_picture_name = "TN_US_RoofsBob2"
                if level_index == "AntarticaA1" and num == 1:
                        target_picture_name = "TN_AntWater2png"
                file = picture_files[num]
                if file:
                        extract_file(modfile, file, target_picture_name)
                else:
                        # use question mark picture
                        if num < 2:
                                file = "Graph/hud/off/Tn_preview_unknow_rules.png"
                        else:
                                file = "Graph/hud/off/TN_PreviewUnknown.png"
                        datafile = open_archive("data.zip")
                        if not datafile:
                                err = "Couldn't open game data.zip archive."
                                return ret
                        extract_file(datafile, file, target_picture_name)

        target_level_name = "Unnamed"
        description = "A fan-made level.   Mad Tracks forever!"
        descriptionCN = ""
        descriptionCNS = ""
        descriptionDE = ""
        descriptionES = ""
        descriptionFR = ""
        descriptionJP = ""
        descriptionKR = ""
        descriptionIT = ""
        descriptionNL = ""
        descriptionPL = ""
        descriptionRU = ""
        target_level_icon = None
        race_style = "race"
        playable_cars = "1"
        with open(os.path.join(DATA_PATH, "Bin", "Levels", target_level_filename + '.dam'), 'r', encoding='utf-8') as damfile:
                for line in damfile:
                        if "displayedname" in line.lower():
                                try:
                                        name = line.split('"', 2)[1]
                                        if len(name) > 0:
                                                target_level_name = name
                                except:
                                        warn.append("Level display name in level .dam file should be between \" \".")
                        if "playablecars" in line.lower():
                                try:
                                        num = line.split('=')[1].strip()
                                        num = num.split('//')[0].strip()
                                        if num not in ['0', '1', '2']:
                                                warn.append("Level playable car types in level .dam file should be 0 (all), 1 (Light/Sport) or 2 (Sport).")
                                        else:
                                                playable_cars = num
                                except:
                                        warn.append("Invalid level playable car types in level .dam file.")
                        # choose level icon based on game style
                        if "racestyle" in line.lower() and not target_level_icon:
                                try:
                                        race_style = line.split('"', 2)[1]
                                        target_level_icon = icon_table[race_style]
                                except:
                                        warn.append("Level race style in level .dam file should be between \" \".")
                        # differentiate between race styles, there is no easy way to detect croquet races
                        if "cartype" in line.lower() and race_style == "race":
                                try:
                                        car_type = line.split('"', 2)[1]
                                        if car_type.lower() == "race":
                                                target_level_icon = "Menu_Challenge_Race"
                                except:
                                        warn.append("Level default car type in level .dam file should be between \" \".")
                        if "championtype" in line.lower() and race_style == "race":
                                try:
                                        champion_type = line.split('"', 2)[1]
                                        if champion_type.lower() == "time":
                                                target_level_icon = "Menu_Challenge_Clock"
                                except:
                                        warn.append("Level champion type in level .dam file should be between \" \".")
                        if "description" in line.lower():
                                try:
                                        desc = line.split('"', 2)[1]
                                        if len(desc) == 0:
                                                continue
                                        if "descriptioncns" in line.lower():
                                                descriptionCNS = desc
                                        elif "descriptioncn" in line.lower():
                                                descriptionCN = desc
                                        elif "descriptionde" in line.lower():
                                                descriptionDE = desc
                                        elif "descriptiones" in line.lower():
                                                descriptionES = desc
                                        elif "descriptionfr" in line.lower():
                                                descriptionFR = desc
                                        elif "descriptionjp" in line.lower():
                                                descriptionJP = desc
                                        elif "descriptionkr" in line.lower():
                                                descriptionKR = desc
                                        elif "descriptionit" in line.lower():
                                                descriptionIT = desc
                                        elif "descriptionnl" in line.lower():
                                                descriptionNL = desc
                                        elif "descriptionpl" in line.lower():
                                                descriptionPL = desc
                                        elif "descriptionru" in line.lower():
                                                descriptionRU = desc
                                        else:
                                                description = desc
                                except:
                                        warn.append("Level description in level .dam file should be between \" \".")
        if not target_level_icon:
                target_level_icon = "Menu_Challenge_RaceLight"

        settings_files = [] # some settings files are missing in the first Steam release
        for file in level_settings_files:
                if not os.path.exists(os.path.join(DATA_PATH, "Bin", "settings", file)):
                        datafile = open_archive("data.zip")
                        if not datafile:
                                err = "Couldn't open game data.zip archive."
                                return ret
                        if not extract_file(datafile, "Bin/settings/" + file):
                                continue
                settings_files.append(file)
        for file in settings_files:
                # update only the target elements by reading one line in advance
                if "Championship" in file:
                        file_new = shutil.copyfile(os.path.join(DATA_PATH, "Bin", "settings", file), os.path.join(DATA_PATH, "Bin", "settings", file.replace("Championship", "Championship_new")))
                        with open(os.path.join(DATA_PATH, "Bin", "settings", file), 'r', encoding='utf-8', newline="") as src:
                                with open(os.path.join(DATA_PATH, "Bin", "settings", file_new), 'w', encoding='utf-8', newline="") as dest:
                                        target = False
                                        last = False
                                        for line in src:
                                                if target == True and "background " in line.lower():
                                                        # we are on the level icon line
                                                        line = "background = \"" + target_level_icon + '"\n'
                                                if target == True and "playablecars" in line.lower():
                                                        # we are on the playable cars line
                                                        line = "PlayableCars = " + playable_cars + "\n"
                                                if "[" in line:
                                                        if target_level_filename in line:
                                                                # we are in our level section
                                                                target = True
                                                        else:
                                                                target = False
                                                if "[ANT_Bobsleigh]" in line:
                                                        # we are on the last level section
                                                        last = True
                                                dest.write(line)
                                                if last == True and "playablecars" in line.lower():
                                                        # don't write remaining file characters
                                                        break
                        os.remove(os.path.join(DATA_PATH, "Bin", "settings", file))
                        os.rename(os.path.join(DATA_PATH, "Bin", "settings", file_new), os.path.join(DATA_PATH, "Bin", "settings", file))
                if "MadTracks_GAME" in file:
                        with open(os.path.join(DATA_PATH, "Bin", "settings", file), 'r', encoding='utf-16', newline="") as src:
                                with open(os.path.join(DATA_PATH, "Bin", "settings", file), 'r+', encoding='utf-16', newline="") as dest:
                                        split = False
                                        for line in src:
                                                if split == True:
                                                        # delete the level name split line
                                                        split = False
                                                        continue
                                                if line.split('\t', 1)[0] == level_table[level_index][LEVEL_NAMELINE]:
                                                        # we are on the level name line
                                                        number, name, translation = line[:-1].rsplit('\t', 2)
                                                        # if the name is too long to fit in an arcade screen line,
                                                        # quotes are enforced to detect when the line is split
                                                        if translation[0] == '"' and translation[-1] != '"':
                                                                split = True
                                                        if len(target_level_name) > LEVEL_MAX_NAMELEN:
                                                                translation = '"' + target_level_name[:LEVEL_MAX_NAMELEN] + '\n' + target_level_name[LEVEL_MAX_NAMELEN:] + '"'
                                                        else:
                                                                translation = '"' + target_level_name + '"'
                                                        line = number + '\t' + name + '\t' + translation + '\n'
                                                if line.split('\t', 1)[0] == level_table[level_index][LEVEL_DESCLINE]:
                                                        # we are on the level description line
                                                        number, desc, translation = line.rsplit('\t', 2)
                                                        # descriptions are always on a single line and wrapped in-game
                                                        target_level_description = description
                                                        if "simplified" in file.lower() and descriptionCNS != "":
                                                                target_level_description = descriptionCNS
                                                        elif "chinese" in file.lower() and descriptionCN != "":
                                                                target_level_description = descriptionCN
                                                        elif "german" in file.lower() and descriptionDE != "":
                                                                target_level_description = descriptionDE
                                                        elif "spanish" in file.lower() and descriptionES != "":
                                                                target_level_description = descriptionES
                                                        elif "french" in file.lower() and descriptionFR != "":
                                                                target_level_description = descriptionFR
                                                        elif "japanese" in file.lower() and descriptionJP != "":
                                                                target_level_description = descriptionJP
                                                        elif "korean" in file.lower() and descriptionKR != "":
                                                                target_level_description = descriptionKR
                                                        elif "italian" in file.lower() and descriptionIT != "":
                                                                target_level_description = descriptionIT
                                                        elif "dutch" in file.lower() and descriptionNL != "":
                                                                target_level_description = descriptionNL
                                                        elif "polish" in file.lower() and descriptionPL != "":
                                                                target_level_description = descriptionPL
                                                        elif "russian" in file.lower() and descriptionRU != "":
                                                                target_level_description = descriptionRU
                                                        translation = '"' + target_level_description + '"'
                                                        line = number + '\t' + desc + '\t' + translation + '\n'
                                                dest.write(line)
        return True


def install_other(modfile: ZipFile) -> bool:
        """ Returns False on an error after starting the file extraction. """
        global err
        global warn
        print("Installing misc mod {}... ".format(os.path.basename(modfile.filename)), end="")

        ret = True # no files extracted yet
        # check custom assets
        asset_files = []
        for folder in valid_files.keys():
                path = Path(modfile, folder)
                if path.exists() and path.is_dir():
                        for file in path.iterdir():
                                if file.suffix.lower() not in valid_files[folder]:
                                        err = "Unknown extension {} in {}.".format(file.suffix, path.at)
                                        return ret
                                asset_files.append(file.at)

        ret = False # files are being extracted now
        for file in asset_files:
                extract_file(modfile, file)
        return True


def index_help(car: bool = True, level: bool = True) -> None:
        if level:
                print("\n\t[Country]\nLevel [A1]\tLevel [B1]\nLevel [A2]\tLevel [B2]\nLevel [A3]\tLevel [B3]\nLevel [A4]\tLevel [B4]\nLevel [A5]\tLevel [B5]\n")
                print("A level index is \"[Country][A1-B5]\" based on the in-game arcade screen.")
                print("Examples of index: FranceA1, GermanyA3, EnglandB1, USAB4, AntarticaB3")
        if car:
                print("\nA car index is \"[Country][0-2]\", 0 being Heavy type, 1 being Light type, 2 being Sport type.")
                print("Examples of index: France0, Germany1, England2, USA0")


def delete_all_mods() -> None:
        for folder in valid_files.keys():
                filepath = os.path.join(DATA_PATH, folder.replace('/', os.path.sep))
                if not os.path.exists(filepath):
                        continue
                for filename in os.listdir(filepath):
                        os.remove(os.path.join(filepath, filename))


def install_mods(mods) -> int:
        """
        Returns 0 on success,
          1 on user error,
          2 on installation error with partially extracted files.
        """
        global err
        global warn
        first = True
        ret = True
        
        print("Reading mods.txt file...")
        commented = False
        for line in mods:
                # check for block comment markers
                if "*/" in line:
                        commented = False
                        # block comment markers are in their own line
                        continue
                if commented == True:
                        # line is part of a block comment
                        continue
                if "/*" in line:
                        commented = True
                        # block comment markers are in their own line
                        continue
                # remove comments, but keep the newline
                if "//" in line:
                        line = line.rsplit("//", 1)[0]
                        line = line + "\n"
                # remove whitespaces and tabs
                line = line.strip()
                line = line.strip("\t")
                # handle last line
                if "\n" not in line:
                        if len(line) > 1:
                            # last line needs to be read
                            line = line + "\n"
                        else:
                            # last line is blank as it should be
                            continue
                if line == "":
                        # empty line
                        continue
                if first:
                        first = False # at least one mod written in the file
                if '=' in line:        
                        mod_filename = line.split('=', 1)[0].strip()
                        index = line.split('=', 1)[1].strip()
                        if not index:
                                print("\nSTOP: Mod \"{}\" has an empty index.".format(mod_filename))
                                return 1
                else:
                        mod_filename = line.strip()
                        index = None
                if not '.' in mod_filename:
                        mod_filename += ".zip"
                if mod_filename == "data.zip":
                        print("\nSTOP: data.zip is the game's archive, not a mod!")
                        return 1
                modfile = open_archive(mod_filename)
                if modfile:
                        if index:
                                levels_dir = Path(modfile, "Bin/Levels/")
                                if levels_dir.exists() and levels_dir.is_dir():
                                        if index in level_table.keys():
                                                ret = install_level(modfile, index)
                                        else:
                                                print("\nSTOP: Mod \"{}\" has invalid level index: \"{}\"".format(mod_filename, index))
                                                index_help(car=False)
                                                return 1

                                else:
                                        if index in car_table.keys():
                                                ret = install_car(modfile, index)
                                        else:
                                                print("\nSTOP: Mod \"{}\" has invalid car index: \"{}\"".format(mod_filename, index))
                                                index_help(level=False)
                                                return 1

                        else:
                                install_other(modfile)
                        modfile.close()
                        if err != "":
                                print("FAILED")
                                error(err)
                                err = ""
                                print()
                                if ret == False:
                                        # installed files could be unstable
                                        return 2
                        else:
                                print("SUCCESS")
                                if warn != []:
                                        for msg in warn:
                                                warning(msg)
                                        warn = []
                                        print()
                else:
                        print("\nSTOP: " + err)
                        err = ""
                        return 1
        if first:
                print("No mods to install in mods.txt")
                return 1
        print("Installation completed.")
        return 0


if __name__ == '__main__':
        if not DATA_PATH.endswith("Tracks" + os.sep + "Data" + os.sep):
                error("This script needs to be located in the game's \"Data\" folder to function.")
        else:
                ret = 1
                while ret != 0:
                        if not os.path.exists(os.path.join(DATA_PATH, "mods.txt")):
                                print("No mods.txt file found in the \"Data\" folder.")
                                with open(os.path.join(DATA_PATH, "mods.txt"), 'w') as mods:
                                        mods.write("// for a car or level mod\nzipname = index\n\n// for a misc mod\nzipname\n")
                                print("A template mods.txt file was created to help you get started.")
                                index_help()
                                print()
                        else:
                                with open(os.path.join(DATA_PATH, "mods.txt"), 'r') as mods:
                                        delete_all_mods()
                                        ret = install_mods(mods)
                        if ret == 1:
                                char = input("Fix mods.txt and press 'Enter' to retry, or type 'q' to quit\n")
                                if char.lower() == 'q':
                                        sys.exit(0)
                                print()
                        elif ret == 2:
                                print("The mod was partially installed. Modded files may be in an inconsistent state.")
                                input("Fix the broken mod or remove it from mods.txt and press 'Enter' to retry a clean installation.\n")
                                print()
        input("\nPress 'Enter' to quit\n")
        sys.exit(0)
