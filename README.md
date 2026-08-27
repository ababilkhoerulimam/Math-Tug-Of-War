<div align="center">
  <img src="assets/images/indicator.png" alt="Math Tug of War Logo" width="96" height="96">

  <h1>math-tug-of-war</h1>
  <p><strong>Real-Time Mathematical Tug-of-War Battle Game in Pygame</strong></p>

  <p align="center">
    <img src="https://img.shields.io/badge/Language-Python_3-3776AB?style=flat-square&logo=python&logoColor=white" alt="Language">
    <img src="https://img.shields.io/badge/Framework-Pygame-green?style=flat-square" alt="Framework">
    <img src="https://img.shields.io/badge/Status-Active-success?style=flat-square" alt="Status">
  </p>

  <p align="center">
    A competitive, math-driven tug-of-war arcade game built with Python and Pygame featuring multi-tiered arithmetic, calculus, and algebra problems across Player-vs-Bot and local multiplayer modes.
  </p>
</div>

## Tech Stack

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![Markdown](https://img.shields.io/badge/markdown-%23000000.svg?style=for-the-badge&logo=markdown&logoColor=white)
![Git](https://img.shields.io/badge/git-%23F05033.svg?style=for-the-badge&logo=git&logoColor=white)

## Overview

Math Tug of War transforms mental math drills into a fast-paced competitive tug-of-war contest. Two sides race against each other and against the clock to solve math problems. Each correct answer pulls the rope toward the player's side, while incorrect inputs stall progress. The match ends when one side pulls the rope marker past the target boundary line.

The game supports solo play against an automated Bot with adaptive difficulty and simulated human-like keystroke delays, as well as local head-to-head competition with custom player names and persistent high-score tracking.

## Verified Features

- Multiple game modes: Player vs Player (PvP) with custom name entry, and Player vs BOT (PvBot).
- Four progressive difficulty tiers: EASY, MEDIUM, HARD, and NIGHTMARE.
- Intelligent Bot opponent with difficulty-scaled response times and typing cadence.
- Rich math engine generating integer arithmetic, fractions, square and cube roots, polynomial limits, definite integrals, derivatives, factorials, and modular arithmetic.
- Dynamic game settings: toggleable background music, audio sound effects, volume slider, and adjustable target pull distance (3 to 20 pulls).
- On-screen touch/mouse numerical keypad support for both players alongside physical keyboard inputs.
- Persistent local leaderboard saved to JSON format tracking fastest winning times by difficulty tier.
- Fullscreen mode support with hotkey toggle (Alt + Enter).

## Mathematics Curriculum by Difficulty

The question generator dynamically synthesizes balanced math challenges according to the selected tier:

1. EASY Tier:
   Basic addition, subtraction, and multiplication on positive integers up to 20.
2. MEDIUM (MID) Tier:
   Larger integer arithmetic up to 50, plus fraction addition and subtraction with simplified fraction representations.
3. HARD Tier:
   Multi-digit arithmetic up to 100, fraction operations, combined square and cube roots, linear limits, and definite polynomial integrals.
4. NIGHTMARE Tier:
   Advanced high school and calculus mathematics including roots, limits, definite integrals, first-order derivatives evaluated at specific values, factorial permutations, and modular arithmetic.

## Core Mechanics and Mathematical Model

The tug-of-war rope state is tracked as a discrete integer offset from the center position.

Let $P_t \in \mathbb{Z}$ represent the rope position at step $t$, where $P_0 = 0$. When the left player answers correctly, the rope shifts left ($P_{t+1} = P_t - 1$). When the right player or bot answers correctly, the rope shifts right ($P_{t+1} = P_t + 1$).

The win condition evaluates against the configured target threshold $T_{\text{target}}$:

$$
|P_t| \ge T_{\text{target}}
$$

Sample problem generation models implemented in the game engine:

- Derivative Evaluation:

$$
\frac{d}{dx} \left( ax^2 + bx \right) \Big|_{x = x_0} = 2ax_0 + b
$$

- Definite Integrals:

$$
\int_{0}^{k} 2x \, dx = k^2 \quad \text{or} \quad \int_{0}^{k} 3x^2 \, dx = k^3
$$

- Linear Limits:

$$
\lim_{x \to a} (mx \pm c) = ma \pm c
$$

- Factorial Differences and Quotients:

$$
n! - (n - 1)! \quad \text{or} \quad \frac{n!}{(n - 2)!} = n(n - 1)
$$

## System Architecture

The codebase is organized into focused, single-responsibility modules under `src/`:

1. Application Entrypoint (`main.py` and `src/main.py`):
   Initializes Pygame display, sets fullscreen canvas, manages top-level screen state transitions (main menu, name entry, gameplay, audio settings, leaderboard, game over), and coordinates the main event dispatch loop.

2. Gameplay and Simulation Engine (`src/engine.py`):
   Encapsulates match state, countdown sequence, question lifecycle timer, bot decision timer and keystroke simulation, position updates, keypad bindings, and in-game pause/settings drawer overlay.

3. User Interface and Screen Views (`src/ui.py`):
   Provides reusable wood-textured `Button` widgets with hover effects, grid background renderers, `MainMenu`, `AudioSettingsScreen`, `NameInputScreen`, `LeaderboardScreen`, and `GameOverScreen` view components.

4. Question Generation and Data Persistence (`src/utils.py`):
   Contains procedural math question generators across all 4 difficulty tiers, answer parsing (handling both integer, float tolerance, and fractional representations via Python's `fractions.Fraction`), and JSON file serialization for leaderboards.

5. Asset and Audio Management (`src/assets.py`):
   Centralized loader for pixel fonts, sprite sheets, player avatars, rope textures, wallpapers, background music streaming, and sound effect triggers.

6. Configuration Constants (`src/config.py`):
   Global game parameters, color palettes, state identifiers, default difficulty, and audio settings.

## Repository Structure

- `main.py`: Root launcher script that executes the game package.
- `requirements.txt`: Project Python dependency manifest (`pygame`).
- `.gitignore`: Ignore definitions for bytecode, virtual environments, editor caches, and runtime data.
- `src/`: Core application source package.
  - `src/__init__.py`: Package initialization.
  - `src/main.py`: Main state machine and event handling loop.
  - `src/engine.py`: Core game engine, bot AI, and rope state logic.
  - `src/ui.py`: Menu systems, buttons, input fields, and HUD renderers.
  - `src/utils.py`: Procedural math generators and leaderboard I/O helpers.
  - `src/assets.py`: Image, audio, and font resource loaders.
  - `src/player.py`: Player state tracking data structures.
  - `src/config.py`: Game constants, screen dimensions, and shared configuration.
- `assets/`: Media resources.
  - `assets/fonts/`: Pixel typography files (`BoldPixels.ttf`, `BoldPixels.otf`).
  - `assets/images/`: Backgrounds, rope sprite, avatars, indicators, and UI graphics.
  - `assets/sounds/`: Background music and interactive sound effects.
- `data/`: Local persistent data storage.
  - `data/pvbot_leaderboard.json`: High score records for Player vs Bot matches.

## Prerequisites and Installation

### Prerequisites

- Python 3.8 or higher.
- Operating System: Windows, macOS, or Linux with graphical desktop environment and audio output.

### Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/ababilkhoerulimam/math-tug-of-war.git
   cd math-tug-of-war
   ```

2. Create and activate a virtual environment (optional but recommended):

   On Windows (PowerShell):
   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

   On Linux/macOS:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install required dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## How to Play and Controls

1. Launch the game:

   ```bash
   python main.py
   ```

2. Select your desired game mode (Player vs Player or Player vs BOT) and difficulty level.
3. If playing PvP, enter names for both contestants.
4. Solve the displayed math expression as quickly as possible:
   - Left Player (Keyboard): Type digits using number keys, `/` for fractions, `.` for decimal point, `Backspace` to delete, and `Enter` to submit.
   - Both Players (Mouse/Touch): Click the on-screen numeric keypad (`0-9`, `/`, `.`, `C` to clear, `ENTER` to submit).
   - In-Game Menu: Click `Opt` to adjust target pull length or return to menu, or click `Reset` to restart the current round.
   - Global Hotkeys: Press `ESC` to return to main menu; press `Alt + Enter` to toggle fullscreen mode.

## Authors

- Ababil Khoerul Imam
- Alena Destria Pramesti
- Sabrina

