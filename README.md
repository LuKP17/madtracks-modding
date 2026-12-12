# Mad Tracks Modding

Mad Tracks has a modding-friendly feature allowing to install mods by extracting files to the game's data folder.  
This project is a fan-made tool relying on this feature to easily install and manage mods for the Steam version of Mad Tracks.
You will also find instructions on how to package your own mods that can be installed with this tool.

## Requirements

* Mad Tracks version Steam 2020 (older versions not tested)
* Python (tested with Python 3.15 on Windows and Linux)

## Managing mods

1) Put the **mod_installer.py** file in the Steam game `Data` folder, something like `...\Steam\steamapps\common\Mad Tracks\Data`  
Right click on the file, click "Properties" and set "Open With:" to "Python". This allows to launch the mod installer by double-clicking on it.

2) Put the mods in the `Data` folder to be accessible by the mod installer script.  
Mods have the `.zip` extension. The exception is **data.zip**, which contains the original game files and shouldn't be touched.

3) Create a **mods.txt** file in that same folder to tell the installer which mods to install.  
This file is a list of mods that will be installed from top to bottom. Adding or removing a mod to the game just becomes adding or removing a line in this file and launching the installer script. Mods can also be reordered and disabled.

4) Execute **mod_installer.py**, a console will show up with the installation progress and guide you if **mods.txt** is invalid.

5) Restart the game if it was open.

If you want to go back to the original game, simply delete the `Bin`, `Gfx` and `Graph` subfolders. They contain all of the installed mods files.

### Tutorial

![Setup](images/setup.png)

Here is an example of a Mad Tracks game `Data` folder with the mod installer script and a few mods ready to be installed.  
As you can see from the picture above, **mods.txt** contains one mod per line.

The first mod to install is **EnableFreeCam.zip**, which replaces a single game settings file.

The next mod to install, **OldMirage.zip**, is a car mod. Mad Tracks doesn't support new cars or levels, so you need to specify the car or level to replace with "=". In this case, the french sport car will be replaced (0 means heavy, 1 means light, 2 means sport).

The last mod to install, **UKStairsUphill.zip**, is a level mod. The index of the level to replace is based on the in-game arcade screen in english. "EnglandB5" is the "Sweet tooth" level (see the image below).

The other mods were disabled by putting "//" in front, which is the marker for comments. If you want to disable lots of mods, you can use block comments by putting "/\*" on a line before the mods to disable, and "\*/" on a line after these mods.

![Arcade screen](images/arcade_screen.png)

### Limitations

Portuguese language isn't supported, level names and descriptions won't be updated. Consider switching to another language in-game.  
Some asian languages level descriptions leave the description box when no translation is available.

## Packaging mods

You will likely create mods by working with the original game files, so create a work folder and extract the game's **data.zip** archive there.  
A Mad Tracks mod is a single `.zip` file replicating the folder structure you get after extracting **data.zip**. Here is a breakdown of this folder structure:
```
Bin/Descriptors/
    - .ini files describing a game object's properties
Bin/Levels/
    - .dam files with level settings and rules
    - .gra files with AI paths data
    - .ini files with object instances position and rotation in a level
Bin/settings/
    - .csv files with translations of the game strings in supported languages
    - .ini files with car settings, miscellaneous game settings and configuration files
Bin/universes/
    - .ini files with world settings

Gfx/Anims/Materials/
    - .lda files with textual animation data
Gfx/Anims/Objects/
    - .lda files with textual animation data

Gfx/Lightmaps/
    - .dds lightmap textures
    - .ldl files with lightmap UV mapping data

Gfx/models/Anims/
    - .lda files with textual animation data
Gfx/models/Collision/
    - .ldo files with binary game object data
Gfx/models/Geometry/
    - .ldo files with binary game object data (more than geometry data, contrary to the folder name)
Gfx/models/Materials/
    - .lda files with textual UV animation data
    - .ldm files describing material properties
Gfx/models/Particles/
    - .ldp files describing particle properties

Graph/hud/in/
    - .png HUD textures
Graph/hud/off/
    - .dds or .png menu screens textures

Graph/maps/High/
    - .dds or .png files for level, world and car textures
```
In a lot of cases, filenames in the mod should match the original filenames to be picked up by the game.

For car or level mods, the installer expects specific files to be present in the mod. Otherwise, detailed error messages will be printed with the missing or misnamed mod files.  

For a car mod, the standard is to have 8 car models in `Gfx/models/Geometry/` and 8 car textures in `Graph/maps/High/` to support all teams (orange, blue, green etc...). If you don't want to make a car texture for each team color, you can provide only 1 car model/texture and let the installer duplicate the files automatically, at the cost of all teams looking the same.  
For the car preview pictures in `Graph/hud/off/`, the filename should end with the team number ("1" for the orange team, "2" for the blue team etc...)  
For the car settings in `Bin/settings/`, you can optionally add the following lines at the start of the `.ini` file to specify the car type:
```
[custom]
CarType = 1   // 0 (heavy car), 1 (light car), or 2 (sport car)
```
This allows to trigger an installer warning if the car being replaced by this mod is of a different type.

For a level mod, the level settings file in `Bin/Levels/` needs to be edited manually. The `[base]` section in this file determines the game rules also read by the installer to update level select screen elements. You also need to set the `ChampionType` line in the `[objectives]` section correctly. Finally, you can optionally add the following lines:
```
[custom]
PlayableCars = 1   // 0 (heavy, light and sport cars), 1 (light and sport cars), 2 (sport cars only)
Description = "English level select screen description."
DescriptionFR = "French level select screen description."
DescriptionPL = "Polish level select screen description."
DescriptionDE = "German level select screen description."
DescriptionES = "Spanish level select screen description."
DescriptionCN = "Chinese level select screen description."
DescriptionCNS = "Simplified chinese level select screen description."
DescriptionJP = "Japanese level select screen description."
DescriptionKR = "Korean level select screen description."
DescriptionNL = "Dutch level select screen description."
DescriptionIT = "Italian level select screen description."
DescriptionRU = "Russian level select screen description."
```
For the level preview pictures in `Graph/hud/off/`, the filename should end with the picture number ("1", "2" or "3"). In the [resources](resources/) folder, you will find empty versions of the preview pictures to copy directly to your mod files.

In the end, the best way to learn how to package mods is to look at existing mods as examples.

Before publishing your mod `.zip` file, make sure to:
* give the mod a **clear and descriptive name**
* install only your mod using the **mod_installer.py** script without errors
* playtest the mod

## Disclaimer

Even if the mod installer script only works in the game `Data` folder and extracts files from specific filepaths inside a mod `.zip` file, installing fan-made mods comes with a security risk.  
The mod installer is a small, unofficial tool written by a childhood fan of the game.

## License

This project is licensed under the MIT License - see the LICENSE file for details
