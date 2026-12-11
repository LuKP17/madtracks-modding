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

## Packaging mods

*Working on it!*

## Disclaimer

Even if the mod installer script only works in the game `Data` folder and extracts files from specific filepaths inside a mod `.zip` file, installing fan-made mods comes with a security risk.  
The mod installer is a small, unofficial tool written by a childhood fan of the game.

## License

This project is licensed under the MIT License - see the LICENSE file for details
