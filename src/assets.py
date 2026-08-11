import pygame
import os
from src.config import *

def get_font(size):
    font_files = [
        "assets/fonts/BoldPixels.ttf", 
        "assets/fonts/BoldPixels.otf", 
        "assets/fonts/pixel.ttf"
    ]
    for f in font_files:
        if os.path.exists(f):
            try:
                return pygame.font.Font(f, size)
            except:
                pass
    return pygame.font.SysFont("arial", size, bold=True)

FONT_XL = get_font(50)
FONT_L = get_font(30)
FONT_M = get_font(20)
FONT_S = get_font(16)

# Load image helper
def robust_load_image(filenames, scale_size=None):
    for name in filenames:
        if os.path.exists(name):
            try:
                img = pygame.image.load(name)
                if scale_size:
                    img = pygame.transform.scale(img, scale_size)
                return img
            except Exception as e:
                print(f"Failed to load {name}: {e}")
    return None

# Load assets - PATH DISESUAIKAN
WALLPAPER_IMG = robust_load_image(["assets/images/wallpaper.png", "assets/images/wallpaper.jpg"], (SCREEN_W, SCREEN_H))
INGAME_WALLPAPER_IMG = robust_load_image(["assets/images/ingamewallpaper.png", "assets/images/ingamewallpaper.jpg"], (SCREEN_W, SCREEN_H))
TARGET_LINE_IMG = robust_load_image(["assets/images/target.png"], (60, 80))
INDICATOR_IMG = robust_load_image(["assets/images/indicator.png"], (64, 64))
PLAYER_LEFT_IMG = robust_load_image(["assets/images/character1.png", "assets/images/character1.jpg"], (100, 100))
PLAYER_RIGHT_IMG = robust_load_image(["assets/images/character2.png", "assets/images/character2.jpg"], (100, 100))

# Load rope image - PATH DISESUAIKAN
ROPE_IMG = None
if os.path.exists("assets/images/tali.png"):
    try:
        loaded_rope = pygame.image.load("assets/images/tali.png")
        rope_h = 850
        ratio = loaded_rope.get_width() / loaded_rope.get_height()
        rope_w = int(rope_h * ratio)
        if rope_w < SCREEN_W * 1.5:
            rope_w = int(SCREEN_W * 1.5)
        ROPE_IMG = pygame.transform.scale(loaded_rope, (rope_w, rope_h))
    except:
        pass

SOUND_CLICK = None
SOUND_CORRECT = None
SOUND_WRONG = None
SOUND_COUNTDOWN = None
SOUND_TIMEOUT = None
SOUND_WIN = None
SOUND_LOSE = None

def load_game_sounds():
    global SOUND_CLICK, SOUND_CORRECT, SOUND_WRONG, SOUND_COUNTDOWN, SOUND_TIMEOUT, SOUND_WIN, SOUND_LOSE
    try:
        if os.path.exists("assets/sounds/maintheme.mp3"):
            pygame.mixer.music.load("assets/sounds/maintheme.mp3")
            update_background_music()
        if os.path.exists("assets/sounds/click.mp3"):
            SOUND_CLICK = pygame.mixer.Sound("assets/sounds/click.mp3")
        if os.path.exists("assets/sounds/correct.mp3"):
            SOUND_CORRECT = pygame.mixer.Sound("assets/sounds/correct.mp3")
        if os.path.exists("assets/sounds/incorrect.mp3"):
            SOUND_WRONG = pygame.mixer.Sound("assets/sounds/incorrect.mp3")
        if os.path.exists("assets/sounds/countdown.mp3"):
            SOUND_COUNTDOWN = pygame.mixer.Sound("assets/sounds/countdown.mp3")
        if os.path.exists("assets/sounds/timeout.mp3"):
            SOUND_TIMEOUT = pygame.mixer.Sound("assets/sounds/timeout.mp3")
        if os.path.exists("assets/sounds/win.mp3"):
            SOUND_WIN = pygame.mixer.Sound("assets/sounds/win.mp3")
        if os.path.exists("assets/sounds/lose.mp3"):
            SOUND_LOSE = pygame.mixer.Sound("assets/sounds/lose.mp3")
    except Exception as e:
        print(f"Error loading sounds: {e}")

def update_background_music():
    if GAME_SETTINGS['music_on']:
        if not pygame.mixer.music.get_busy():
            try:
                pygame.mixer.music.play(-1)
            except:
                pass
        pygame.mixer.music.unpause()
        pygame.mixer.music.set_volume(GAME_SETTINGS['volume'])
    else:
        pygame.mixer.music.pause()

def play_sfx(sound_obj):
    if sound_obj and GAME_SETTINGS['sfx_on']:
        sound_obj.set_volume(GAME_SETTINGS['volume'])
        sound_obj.play()

def play_win_sound():
    pygame.mixer.music.stop()
    play_sfx(SOUND_WIN)

def play_lose_sound():
    pygame.mixer.music.stop()
    play_sfx(SOUND_LOSE)

def restart_bg_music():
    if not pygame.mixer.music.get_busy() and GAME_SETTINGS['music_on']:
        try:
            pygame.mixer.music.play(-1)
        except:
            pass
    update_background_music()

load_game_sounds()
