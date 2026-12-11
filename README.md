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
2. Extract
