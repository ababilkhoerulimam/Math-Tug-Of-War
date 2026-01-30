Math Tug of War

Math Tug of War is a two-player educational game developed using Python and Pygame. The game combines basic mathematics with competitive gameplay, where players race to solve math problems in order to pull their opponent across the boundary line.

This project is designed to demonstrate fundamental game development concepts, clean asset organization, and interactive logic using Python.

Overview

The game is played locally by two players on a single keyboard. Each correct answer moves the rope toward the player’s side, while incorrect answers result in no progress. The winner is the player who successfully pulls the opponent past the center boundary.

The project emphasizes clarity, simplicity, and maintainable structure, making it suitable as an introductory game development portfolio piece.

Key Features

- Local multiplayer support using a single keyboard
- Math problem generation including addition, subtraction, multiplication, and division
- Real-time competitive mechanics
- Persistent leaderboard stored using JSON
- Structured asset management for images, sounds, and fonts

Project Structure

assets/  
Contains all visual, audio, and font resources used in the game.

data/  
Stores game-related data such as the leaderboard in JSON format.

main.py  
The main entry point of the game, containing the core game loop and logic.

requirements.txt  
Lists required external libraries.

README.md  
Project documentation and usage guide.

How to Run

1. Ensure Python is installed on your system.
2. Install the required dependency:
   pip install -r requirements.txt
3. Start the game:
   python main.py

Controls

Player 1 (left side)
- Uses number keys 1–9 above the letter keys

Player 2 (right side)
- Uses numpad keys 1–9

General
- Press ESC to pause or exit the game

Technical Highlights

- Built with Python and Pygame
- Modular asset organization for scalability
- Cross-platform compatible file handling
- Simple yet extensible game logic

Purpose

This project was created as a learning-focused game development exercise, showcasing problem-solving skills, structured coding practices, and the ability to deliver a complete playable application.

Author

Ababil Khoerul Imam
