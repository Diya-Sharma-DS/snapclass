# 🍪 Oreo Escape — Cave Adventure Platformer

> *Dodge, dig, and dive your way out of the mines.*

A 2D side-scrolling platformer written in C++ with SFML. Guide Oreo through four themed mines, collecting diamonds, dodging enemies and hazards, and finding the glowing exit door before you run out of lives.

![C++](https://img.shields.io/badge/C++-14-blue)
![SFML](https://img.shields.io/badge/SFML-2.x-green)
![CMake](https://img.shields.io/badge/CMake-Ninja-orange)
![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey)

<!-- Add a screenshot of the main menu here -->
<!-- ![Main Menu](screenshots/main-menu.png) -->

---

## 📑 Table of Contents

- [Features](#-features)
- [Levels](#-levels)
- [Tech Stack](#-tech-stack)
- [System Architecture](#-system-architecture)
- [Getting Started](#-getting-started)
- [Controls & How to Play](#-controls--how-to-play)
- [Game Demo](#-game-demo)
- [Roadmap](#-roadmap)
- [Acknowledgements](#-acknowledgements)

---

## ✨ Features

- **Four themed levels**: Cave Mine, Ice Mine, Underwater Mine and AI Mine, each with its own layout and movement rules.
- **Full menu system**: Main menu, Map, Settings, Instructions and Shop pages with an animated background.
- **Collectibles & HUD**: collect diamonds while a live HUD tracks level, lives, diamonds and score.
- **Enemies & hazards**:
  - Patrolling enemies (bats, and swimming fish underwater)
  - Falling icicle traps (Ice Mine)
  - Lava platforms (AI Mine)
  - A chaser enemy that follows your trail (AI Mine)
- **Hammer & boulder puzzle**: pick up the hammer and smash the boulder to reach the exit.
- **Game states**: pause, level complete, game over and a win screen after the final level.
- **Shop**: spend diamonds on a Speed Boost, Extra Life, Shield or the Oreo Outfit cosmetic.
- **Animated sprites**: frame-based animation for the player and enemies.

---

## 🗺️ Levels

| # | Level | Highlights |
|---|---|---|
| 1 | **Cave Mine** | Standard platforming with bats, diamonds and a hammer to find |
| 2 | **Ice Mine** | Slippery ice platforms and falling icicle traps |
| 3 | **Underwater Mine** | Free-swim movement (no gravity) and swimming enemies |
| 4 | **AI Mine** | Lava platforms and a chaser that follows your trail |

---

## 🧱 Tech Stack

| Layer | Tools |
|---|---|
| Language | C++14 |
| Graphics | SFML 2.x (Graphics module) |
| Build system | CMake with Ninja |
| IDE | Visual Studio 2022+ |
| Version control | Git & GitHub |

---

## 🏗️ System Architecture

The game logic lives in `main.cpp`, organised into small structs and two main classes.

```
                    ┌──────────────────────────┐
                    │          Game            │
                    │ window · textures · menus│
                    │ levels · main loop       │
                    └────────────┬─────────────┘
                                 │ input / update / draw
        ┌────────────────────────┼───────────────────────┐
        ▼                        ▼                       ▼
┌───────────────┐       ┌────────────────┐      ┌─────────────────┐
│    Player     │       │  Game States   │      │   Menu Pages    │
│ move · jump   │       │ MENU · PLAYING │      │ MAIN_MENU · MAP │
│ collide · hit │       │ PAUSED         │      │ SETTINGS        │
│ hammer · lives│       │ LEVEL_COMPLETE │      │ INSTRUCTIONS    │
└───────────────┘       │ GAME_OVER      │      │ SHOP            │
                        └────────────────┘      └─────────────────┘
```

### Core components

| Component | Role |
|---|---|
| `Game` | Owns the window, textures, menus, levels and the main loop. Handles input, updates and drawing for each game state. |
| `Player` | Movement, jumping, collisions, animation, lives and the hammer. |

### World objects

| Object | Description |
|---|---|
| `Platform` | Collision tile, optionally textured and optionally breakable |
| `Diamond` | Bobbing collectible |
| `Enemy` | Patrols left and right, can swim vertically, cycles animation frames |
| `Icicle` | Falling trap that triggers above the player and respawns |
| `Chaser` | Follows the player's recorded trail using simplified platformer physics, respawns if it falls |
| `Hammer` | Pickup needed to complete the level |
| `LavaPool` / `FallingRock` | Additional hazard types |

### Level loading

Each level builds its own platforms, enemies, pickups and hazards when it is loaded, and sets the player and chaser spawn points. Level 3 switches the player to free-swim movement, and Level 4 enables the chaser.

---

## 🚀 Getting Started

### Prerequisites

- Windows 10 or 11
- Visual Studio 2022 or newer with the **Desktop development with C++** workload (including *C++ CMake tools for Windows*)
- Git

SFML 2.x is included as a Git submodule in `lib/SFML`, so you don't need to install it separately.

### 1. Clone the repository (with submodules)

```bash
git clone --recursive https://github.com/<your-username>/<your-repo-name>.git
cd <your-repo-name>
```

Already cloned without `--recursive`?

```bash
git submodule update --init --recursive
```

### 2. Build and run in Visual Studio

1. Choose **File → Open → Folder…** and select the project folder (the one containing `CMakeLists.txt`).
2. Wait for CMake to finish configuring (look for `CMake generation finished` in the Output window).
3. Select the **x64 Debug** configuration in the toolbar.
4. Choose `EscapeOreo.exe` as the startup item.
5. Press **F5** to build and run.

> **Important:** the game loads images using relative paths such as `tiles/lava.png`, so it must run with the project folder as its working directory.

Add a `launch.vs.json` (right-click `CMakeLists.txt` → *Add Debug Configuration* → *Default*) and set:

```json
{
  "version": "0.2.1",
  "defaults": {},
  "configurations": [
    {
      "type": "default",
      "project": "CMakeLists.txt",
      "projectTarget": "EscapeOreo.exe (bin\\EscapeOreo.exe)",
      "name": "EscapeOreo.exe (bin\\EscapeOreo.exe)",
      "currentDir": "${workspaceRoot}"
    }
  ]
}
```

Alternatively, copy the `tiles` folder next to the built `.exe`.

### 3. Build from the command line

Open an **x64 Native Tools Command Prompt for VS**, then:

```bash
cmake --preset x64-debug
cmake --build out/build/x64-debug
out\build\x64-debug\bin\EscapeOreo.exe
```

> Run the last command from the project root so the `tiles` folder is found.

---

## 🎮 Controls & How to Play

### Controls

| Key | Action |
|---|---|
| `←` `→` / `A` `D` | Move left and right |
| `Space` / `W` / `↑` | Jump |
| `E` | Use the hammer on the boulder |
| `Esc` | Pause or resume |
| `R` | Restart the current level |
| `Enter` | Continue to the next level, or return to the menu after winning |

### How to play

1. Click **START ADVENTURE** on the main menu.
2. Collect diamonds and avoid enemies and hazards.
3. Find the hammer and break the boulder.
4. Reach the glowing exit door to finish the level.
5. You have **3 lives**. Lose them all and it's game over.

---

## 🖼️ Game Demo

| Main Menu | Gameplay |
|---|---|
| ![Main Menu](screenshots/main-menu.png) | ![Gameplay](screenshots/gameplay.png) |

<!-- Update the image paths above to match your repository -->

---

## 🛣️ Roadmap

- [ ] Sound effects and background music
- [ ] Save progress and high scores
- [ ] More levels and enemy types
- [ ] Gamepad support
- [ ] Linux / macOS builds

---

## 🤝 Contributing

Contributions are welcome! Fork the repo, create a feature branch, and open a pull request.

## 📄 License

Add your license here (e.g. MIT).

## 🙌 Acknowledgements

Developed by **<your name / team>**.

- [SFML](https://www.sfml-dev.org/) for the graphics library
- Art assets: *add your asset credits here*
