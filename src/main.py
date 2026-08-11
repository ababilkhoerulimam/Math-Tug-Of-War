import pygame
import sys
from src.config import *
from src.assets import *
from src.utils import terminate_program
from src.ui import MainMenu, AudioSettingsScreen, NameInputScreen, LeaderboardScreen, GameOverScreen
from src.engine import Game

def main():
    screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
    pygame.display.set_caption("Math Tug of War - Ultimate")
    clock = pygame.time.Clock()
    current_state = STATE_MAIN_MENU
    game_instance = None
    name_input_screen = None
    leaderboard_screen = None
    game_over_screen = None
    audio_settings_screen = None

    def quit_to_menu():
        nonlocal current_state, game_instance, leaderboard_screen, game_over_screen, audio_settings_screen
        current_state = STATE_MAIN_MENU
        game_instance = None
        leaderboard_screen = None
        game_over_screen = None
        audio_settings_screen = None
        restart_bg_music()

    def show_leaderboard():
        nonlocal current_state, leaderboard_screen
        leaderboard_screen = LeaderboardScreen(quit_to_menu, terminate_program)
        current_state = STATE_LEADERBOARD

    def show_audio_settings():
        nonlocal current_state, audio_settings_screen
        audio_settings_screen = AudioSettingsScreen(quit_to_menu)
        current_state = STATE_AUDIO_SETTINGS

    def start_game_play_callback():
        nonlocal current_state, game_instance
        if GAME_MODE == 'PvBot':
            def pvbot_game_over(reason):
                nonlocal current_state, game_over_screen
                if reason == 'win':
                    game_over_screen = GameOverScreen(
                        reason='pvp',
                        p1_name=PLAYER_NAMES["left"],
                        p2_name="BOT",
                        p1_score=game_instance.left.correct_count,
                        p2_score=game_instance.right.correct_count,
                        return_callback=quit_to_menu
                    )
                else:
                    game_over_screen = GameOverScreen(
                        reason='lose',
                        player_name=PLAYER_NAMES["left"],
                        return_callback=quit_to_menu
                    )
                current_state = STATE_GAME_OVER
            game_instance = Game(DIFFICULTY, GAME_MODE, quit_to_menu)
            game_instance.show_game_over_callback = pvbot_game_over
        else:
            game_instance = Game(DIFFICULTY, GAME_MODE, quit_to_menu)
            game_instance.show_game_over_callback = show_game_over_pvp
        current_state = STATE_GAME_PLAY

    def show_game_over_pvp(p1_name, p2_name, p1_score, p2_score):
        nonlocal current_state, game_over_screen
        game_over_screen = GameOverScreen(
            reason='pvp',
            p1_name=p1_name, p2_name=p2_name,
            p1_score=p1_score, p2_score=p2_score,
            return_callback=quit_to_menu
        )
        current_state = STATE_GAME_OVER

    def start_game_callback():
        nonlocal current_state, name_input_screen
        if GAME_MODE == 'PvP':
            name_input_screen = NameInputScreen(start_game_play_callback, quit_to_menu)
            current_state = STATE_NAME_INPUT
        else:
            PLAYER_NAMES["left"] = "YOU"
            PLAYER_NAMES["right"] = "BOT"
            start_game_play_callback()

    main_menu = MainMenu(start_game_callback, show_leaderboard, show_audio_settings)

    running = True
    while running:
        dt = clock.tick(FPS)
        for ev in pygame.event.get():
            if ev.type == pygame.QUIT:
                terminate_program()
            if ev.type == pygame.KEYDOWN and (ev.key == pygame.K_RETURN and ev.mod & pygame.KMOD_ALT):
                pygame.display.toggle_fullscreen()
            if current_state == STATE_MAIN_MENU:
                main_menu.handle_event(ev)
            elif current_state == STATE_AUDIO_SETTINGS:
                audio_settings_screen.handle_event(ev)
            elif current_state == STATE_NAME_INPUT:
                name_input_screen.handle_event(ev)
            elif current_state == STATE_GAME_PLAY:
                if game_instance.countdown_active:
                    continue
                if ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1:
                    if game_instance.reset_button.rect.collidepoint(ev.pos):
                        play_sfx(SOUND_CLICK)
                        game_instance.reset_game_from_button()
                        continue
                    if game_instance.settings_button.rect.collidepoint(ev.pos):
                        play_sfx(SOUND_CLICK)
                        game_instance.toggle_settings()
                        continue
                    if game_instance.settings_panel.is_visible:
                        game_instance.settings_panel.handle_event(ev)
                        continue
                if not game_instance.settings_panel.is_visible and ev.type == pygame.MOUSEBUTTONDOWN:
                    for b in game_instance.buttons:
                        b.handle_event(ev)
                if ev.type == pygame.KEYDOWN:
                    if ev.key == pygame.K_ESCAPE:
                        quit_to_menu()
                        continue
                    if ev.key in [pygame.K_RETURN, pygame.K_KP_ENTER]:
                        game_instance.submit_input('left')
                    elif ev.key == pygame.K_BACKSPACE:
                        game_instance.left.current_input = game_instance.left.current_input[:-1]
                    elif ev.unicode.isalnum() or ev.unicode in ['.', '/']:
                        if ev.unicode == '.':
                            game_instance.on_decimal('left')
                        elif ev.unicode == '/':
                            game_instance.on_digit('left', ev.unicode)
                        else:
                            game_instance.on_digit('left', ev.unicode)
            elif current_state == STATE_LEADERBOARD:
                leaderboard_screen.handle_event(ev)
            elif current_state == STATE_GAME_OVER:
                game_over_screen.handle_event(ev)

        if current_state == STATE_MAIN_MENU:
            main_menu.draw(screen)
        elif current_state == STATE_AUDIO_SETTINGS:
            audio_settings_screen.draw(screen)
        elif current_state == STATE_NAME_INPUT:
            name_input_screen.draw(screen)
        elif current_state == STATE_GAME_PLAY:
            if game_instance:
                game_instance.update(dt)
                game_instance.draw(screen)
        elif current_state == STATE_LEADERBOARD:
            if leaderboard_screen:
                leaderboard_screen.draw(screen)
        elif current_state == STATE_GAME_OVER:
            if game_over_screen:
                game_over_screen.draw(screen)

        pygame.display.flip()

    terminate_program()
