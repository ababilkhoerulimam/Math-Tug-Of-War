import pygame
pygame.init()
info = pygame.display.Info()
SCREEN_W, SCREEN_H = info.current_w, info.current_h
FPS = 60

# Colors
BG_COLOR = (248, 248, 242)
GRID_COLOR = (220, 220, 220)
WOOD_LIGHT = (233, 165, 83)
WOOD_DARK = (210, 140, 60)
WOOD_BORDER = (94, 44, 12)
TEXT_BROWN = (61, 30, 11)
TEXT_WHITE = (255, 255, 255)
COLOR_P1 = (78, 205, 196)
COLOR_P2 = (255, 107, 107)
COLOR_ROPE_DETAIL = (230, 180, 100)
BLACK_TRANSPARENT = (0, 0, 0, 180)

# Game states
STATE_MAIN_MENU = "main_menu"
STATE_AUDIO_SETTINGS = "audio_settings"
STATE_NAME_INPUT = "name_input"
STATE_GAME_PLAY = "game_play"
STATE_LEADERBOARD = "leaderboard"
STATE_GAME_OVER = "game_over"

# Global config
TARGET_PULL = 8
TIME_PER_QUESTION = 15
DIFFICULTY = 'MID'
GAME_MODE = 'PvP'
PLAYER_NAMES = {"left": "YOU", "right": "BOT"}

LEADERBOARD_FILE_PVBOT = 'data/pvbot_leaderboard.json'
LEADERBOARD_FILE_PVP = 'data/pvp_leaderboard.json'
GAME_SETTINGS = {
    'music_on': True,
    'sfx_on': True,
    'volume': 0.5
}
