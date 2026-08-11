# Math Tug of War

![Python](https://img.shields.io/badge/Python-3.7%2B-blue.svg)
![Pygame](https://img.shields.io/badge/Pygame-2.x-green.svg)
![License](https://img.shields.io/badge/License-MIT-blue.svg)

Math Tug of War is a two-player educational game developed using Python and Pygame. The game combines basic mathematics with competitive gameplay, where players race to solve math problems in order to pull their opponent across the boundary line.

This project is designed to demonstrate fundamental game development concepts, clean asset organization, and interactive logic using Python.

## Table of Contents
- [Overview](#overview)
- [Key Features](#key-features)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation and Setup](#installation-and-setup)
- [How to Play](#how-to-play)
- [Controls](#controls)
- [Technical Highlights](#technical-highlights)
- [Author](#author)

## Overview

The game is played locally by two players on a single keyboard. Each correct answer moves the rope toward the player's side, while incorrect answers result in no progress. The winner is the player who successfully pulls the opponent past the center boundary.

The project emphasizes clarity, simplicity, and maintainable structure, making it suitable as an introductory game development portfolio piece.

## Key Features

- Local multiplayer support using a single keyboard
- Math problem generation including addition, subtraction, multiplication, and division
- Real-time competitive mechanics
- Persistent leaderboard stored using JSON
- Structured asset management for images, sounds, and fonts
- Single Player mode against a configurable BOT

## Project Structure

```text
math-tug-of-war/
├── .gitignore             
├── README.md              
├── requirements.txt       
├── assets/                
│   ├── fonts/
│   ├── images/
│   └── sounds/
├── data/                  
│   └── pvbot_leaderboard.json
└── src/                   
    ├── __init__.py
    ├── config.py
    ├── assets.py
    ├── utils.py           
    ├── player.py          
    ├── ui.py      
    ├── engine.py     
    └── main.py            
```

- `assets/`: Contains all visual, audio, and font resources used in the game.
- `data/`: Stores game-related data such as the leaderboard in JSON format.
- `src/`: The core source code of the application.
  - `config.py`: Configuration variables, color palettes, and global constants.
  - `assets.py`: Centralized asset loader for images, fonts, and sound effects.
  - `utils.py`: Contains helpers for math logic and file operations.
  - `player.py`: Defines the player entity and properties.
  - `ui.py`: Manages all user interface rendering and interactions.
  - `engine.py`: Core game logic and state management.
  - `main.py`: Entry point and main game loop.

## Prerequisites

- Python 3.7 or higher installed on your system.
- Git (optional, for cloning the repository).

## Installation and Setup

1. Clone this repository or download the source code:
   ```bash
   git clone https://github.com/ababilkhoerulimam/math-tug-of-war.git
   cd math-tug-of-war
   ```
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Environment variables are not required for this project.

## How to Play

1. Start the game by executing the main script from the root directory:
   ```bash
   python main.py
   ```
2. Select your game mode (PvP or PvBot) and difficulty level.
3. Solve the math problems displayed on the screen as quickly as possible.
4. The first player to pull the rope past the center target line wins!

## Controls

### Player 1 (Left Side)
- Uses number keys `1-9` above the letter keys
- Uses `/` for fractions
- Uses `.` for decimal values

### Player 2 (Right Side)
- Uses numpad keys `1-9`
- Uses numpad `/` for fractions
- Uses numpad `.` for decimal values

### General
- Press `ESC` to pause or return to the main menu.

## Technical Highlights

- Built purely with Python and Pygame.
- Modular asset organization for scalability.
- Cross-platform compatible file handling and UI rendering.
- Simple yet extensible game logic built with the Single Responsibility Principle.

## Authors

- Ababil Khoerul Imam
- Alena Destria Pramesti
- Sabrina
