<img src="Git Banner Art.png" width="1024" height="384">

# Ao Oni R36 Port

A native ARM64 Linux port of **Ao Oni v6.23 English** for the R36S and R36H Pro Max handhelds.

This port uses [mkxp-z](https://github.com/SaraJLeen/mkxp-z), an open-source implementation of the RPG Maker XP runtime, allowing Ao Oni to run on ARM64 Linux without requiring Windows, Wine, or the original RPG Maker executable.

The original game was created by noprops, with the English translation provided by JMU.

## Features

- Native ARM64 Linux support.
- Runs through the mkxp-z engine.
- Designed for the R36S and R36H Pro Max.
- Uses the original Ao Oni game data.
- Custom launcher for EmulationStation.
- Configured for the handheld's 640×480 display.
- Select + Start shortcut for exiting the game.

## Compatibility

The following hardware and operating system combinations have been tested:

| Device | Operating System | Status |
|---|---|---|
| R36S | (d)Ark4Clone | Tested |
| R36S | dArkOSen | Tested |
| R36H Pro Max | (d)Ark4Clone | Tested |
| R36H Pro Max | dArkOSen | Tested |

## Requirements

You will need the following:

- A compatible R36S or R36H Pro Max handheld.
- A supported operating system listed above.
- Ao Oni v6.23 English game files.
- The official RPG Maker XP RTP (Run Time Package).

**Important:** The original game files and RPG Maker XP RTP are not included in this repository. You must obtain them separately.

## Downloads

### Ao Oni v6.23 English

Download the original game from ModDB:

[Download Ao Oni v6.23 English](https://www.moddb.com/games/ao-oni/downloads/ao-oni-v623-english)

### RPG Maker XP RTP

Ao Oni requires the RPG Maker XP Standard RTP for some of its graphics, audio and other resources.

Download the official RTP from RPG Maker's website:

[ RPG Maker Downloads – RPG Maker XP RTP](https://www.rpgmakerweb.com/downloads)

## Installation

### 1. Install the port

Copy the `AoOni.sh` launcher and the `aooni` folder into your handheld's Ports directory.

The expected directory structure is:

```text
/roms2/ports/   (or /roms/ports/)
├── AoOni.sh
└── aooni/
    ├── mkxp-z
    ├── mkxp.json
    └── ...
```

### 2. Obtain the Ao Oni game files

1. Download **Ao Oni v6.23 English** from the ModDB link above.
2. Extract the downloaded archive on your computer.
3. Locate the following items inside the extracted game directory:
   - `Audio` folder
   - `Game.ini`
   - `Game.rgssad`
4. Copy these into the `aooni` folder on your handheld.

When prompted, merge the game's `Audio` folder with any existing folder rather than replacing it.

### 3. Install the RPG Maker XP RTP

1. Download the official RPG Maker XP RTP from the RPG Maker website.
2. Install the RTP on a Windows computer.
3. Locate the installed **Standard** RTP folder.

The default installation location is commonly:

```text
C:\Program Files (x86)\Common Files\Enterbrain\RGSS\Standard\
```

The exact location may differ depending on your Windows installation.

4. Inside the `Standard` folder, locate:
   - `Audio`
   - `Graphics`
   - `Fonts`
5. Copy these three folders into the `aooni` folder on your handheld.

**Important:** Merge the RTP's `Audio` folder with the existing game `Audio` folder. Do not replace the game's audio files.

### 4. Final directory structure

Once everything has been copied, your installation should look similar to this:

```text
/roms2/ports/
├── AoOni.sh
└── aooni/
    ├── mkxp-z
    ├── mkxp.json
    ├── Game.ini
    ├── Game.rgssad
    ├── Audio/
    │   ├── BGM/
    │   └── SE/
    ├── Graphics/
    ├── Fonts/
    ├── libruby.so.3.1
    ├── libstdc++.so.6
    ├── libgcc_s.so.1
    └── ...
```

The `Audio`, `Graphics` and `Fonts` folders should contain the required resources from both the original game and the RPG Maker XP RTP.

### 5. Launching the game

Return to EmulationStation and open the Ports section.

Select **Ao Oni** to launch the game.

## Controls

The original game uses the following keyboard controls:

| Action | Keyboard |
|---|---|
| Movement | Arrow Keys |
| Cancel / Display Menu | X / Esc / 0 |
| Select / Inspect | C / Enter / Space |
| Fullscreen | Alt + Enter |
| Close Application | Alt + F4 |
| Return to Title | F12 |
| Properties | F1 |

**Exit shortcut:** Press Select + Start to quit the game and return to EmulationStation.

## Technical Information

### Engine

This port uses [mkxp-z](https://github.com/SaraJLeen/mkxp-z), an open-source RPG Maker XP runtime.

The project includes an ARM64 build of the engine and its required runtime libraries.

### Configuration

The active `mkxp.json` configuration includes:

- `enableBlitting: false` – prevents message text overlap.
- `frameSkip: true`
- `vsync: false`
- `smoothScaling: 0`
- `pathCache: true`

### Installation paths

The launcher supports both common Ports locations:

- `/roms2/ports/`
- `/roms/ports/`

## Project Status

**Finished – No Known Bugs**

The port has been tested on all four hardware and operating system combinations listed in the compatibility section.

## Credits

### Original Game
- **noprops** – Creator of Ao Oni.
  - [Official Website](http://mygames888.info/)

### English Translation
- **JMU** – English translation of Ao Oni v6.23.
  - [Translation Website](http://aooni444.blogspot.com/)

### Engine
- **SaraJLeen** – mkxp-z, the RPG Maker XP runtime used by this port.
  - [GitHub Repository](https://github.com/SaraJLeen/mkxp-z)
  - [Games and Projects](https://saralene.tv/games/)

### Port
- **AnubisWithCoffee** – ARM64 port, launcher and handheld integration.

Additional original asset-provider credits are documented in the game's included README.

## Disclaimer

Ao Oni is the property of its original creator, noprops.

This is an unofficial community-made port and is not affiliated with or endorsed by noprops, JMU or the original game's creators.

This repository does not distribute the original game or RPG Maker XP RTP. Users must obtain these files independently and provide them for their own installation.
