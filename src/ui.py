import pygame
from src.config import *
from src.assets import *
from src.utils import terminate_program, load_leaderboard

class Button:
    def __init__(self, rect, text="", callback=None, font=FONT_M):
        self.rect = pygame.Rect(rect)
        self.text = text
        self.callback = callback
        self.font = font
        self.hover = False
    def draw(self, surf):
        fill_color = WOOD_DARK if self.hover else WOOD_LIGHT
        pygame.draw.rect(surf, WOOD_BORDER, self.rect, border_radius=6)
        inner_rect = self.rect.inflate(-6, -6)
        pygame.draw.rect(surf, fill_color, inner_rect, border_radius=4)
        nail_color = (130, 70, 30)
        corners = [
            (inner_rect.left + 3, inner_rect.top + 3),
            (inner_rect.right - 7, inner_rect.top + 3),
            (inner_rect.left + 3, inner_rect.bottom - 7),
            (inner_rect.right - 7, inner_rect.bottom - 7)
        ]
        for x, y in corners:
            pygame.draw.rect(surf, nail_color, (x, y, 4, 4))
        txt = self.font.render(self.text, True, TEXT_BROWN)
        txt_r = txt.get_rect(center=self.rect.center)
        surf.blit(txt, txt_r)
    def handle_event(self, ev):
        if ev.type == pygame.MOUSEMOTION:
            self.hover = self.rect.collidepoint(ev.pos)
        elif ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1:
            if self.rect.collidepoint(ev.pos):
                play_sfx(SOUND_CLICK)
                if self.callback:
                    self.callback()

def draw_grid_background(surf):
    surf.fill(BG_COLOR)
    for x in range(0, SCREEN_W, 40):
        pygame.draw.line(surf, GRID_COLOR, (x, 0), (x, SCREEN_H), 1)
    for y in range(0, SCREEN_H, 40):
        pygame.draw.line(surf, GRID_COLOR, (0, y), (SCREEN_W, y), 1)

class MainMenu:
    def __init__(self, start_game_callback, leaderboard_callback, settings_callback):
        self.start_game = start_game_callback
        self.leaderboard_callback = leaderboard_callback
        self.settings_callback = settings_callback
        self.selected_mode = GAME_MODE
        self.selected_difficulty = DIFFICULTY
        self.buttons = []
        self.create_buttons()
    def create_buttons(self):
        btn_w, btn_h = 240, 55
        center_x = SCREEN_W // 2
        start_y_mode = 200
        self.buttons.append(Button((center_x - btn_w - 10, start_y_mode, btn_w, btn_h), "Player vs Player", lambda: self.select_mode('PvP')))
        self.buttons.append(Button((center_x + 10, start_y_mode, btn_w, btn_h), "Player vs BOT", lambda: self.select_mode('PvBot')))
        start_y_diff = 320
        diff_w = 120
        diff_gap = 10
        total_diff_width = (diff_w * 4) + (diff_gap * 2)
        start_diff_x = center_x - (total_diff_width // 2)
        self.buttons.append(Button((start_diff_x, start_y_diff, diff_w, btn_h), "EASY", lambda: self.select_difficulty('EASY')))
        self.buttons.append(Button((start_diff_x + diff_w + diff_gap, start_y_diff, diff_w, btn_h), "MEDIUM", lambda: self.select_difficulty('MID')))
        self.buttons.append(Button((start_diff_x + 2 * (diff_w + diff_gap), start_y_diff, diff_w, btn_h), "HARD", lambda: self.select_difficulty('HARD')))
        self.buttons.append(Button((start_diff_x + 3 * (diff_w + diff_gap), start_y_diff, diff_w, btn_h), "NIGHTMARE", lambda: self.select_difficulty('NIGHTMARE')))
        start_y_actions = 430
        self.buttons.append(Button((center_x - 150, start_y_actions, 300, 60), "START GAME", self.on_start, FONT_L))
        self.buttons.append(Button((center_x - 150, start_y_actions + 75, 300, 45), "LEADERBOARD", self.leaderboard_callback))
        self.buttons.append(Button((center_x - 150, start_y_actions + 130, 300, 45), "AUDIO SETTINGS", self.settings_callback))
        self.buttons.append(Button((center_x - 150, start_y_actions + 185, 300, 45), "EXIT", terminate_program))
    def select_mode(self, mode):
        self.selected_mode = mode
    def select_difficulty(self, difficulty):
        self.selected_difficulty = difficulty
    def on_start(self):
        global GAME_MODE, DIFFICULTY
        GAME_MODE = self.selected_mode
        DIFFICULTY = self.selected_difficulty
        self.start_game()
    def handle_event(self, ev):
        for b in self.buttons:
            b.handle_event(ev)
    def draw(self, surf):
        if WALLPAPER_IMG:
            surf.blit(WALLPAPER_IMG, (0, 0))
        else:
            surf.fill(BG_COLOR)
        title_txt = "MATH TUG WAR"
        t_shadow = FONT_XL.render(title_txt, True, (0, 0, 0))
        t_main = FONT_XL.render(title_txt, True, TEXT_WHITE)
        surf.blit(t_shadow, (SCREEN_W // 2 - t_shadow.get_width() // 2 + 4, 64))
        surf.blit(t_main, (SCREEN_W // 2 - t_main.get_width() // 2, 60))
        lbl_mode = FONT_L.render("SELECT MODE", True, TEXT_WHITE)
        surf.blit(lbl_mode, (SCREEN_W // 2 - lbl_mode.get_width() // 2, 160))
        lbl_diff = FONT_L.render("DIFFICULTY", True, TEXT_WHITE)
        surf.blit(lbl_diff, (SCREEN_W // 2 - lbl_diff.get_width() // 2, 280))
        for b in self.buttons:
            b.draw(surf)
            is_mode_sel = (b.text == 'Player vs Player' and self.selected_mode == 'PvP') or \
                         (b.text == 'Player vs BOT' and self.selected_mode == 'PvBot')
            is_diff_sel = (b.text == 'EASY' and self.selected_difficulty == 'EASY') or \
                         (b.text == 'MEDIUM' and self.selected_difficulty == 'MID') or \
                         (b.text == 'HARD' and self.selected_difficulty == 'HARD') or \
                         (b.text == 'NIGHTMARE' and self.selected_difficulty == 'NIGHTMARE')
            if is_mode_sel or is_diff_sel:
                pygame.draw.rect(surf, (255, 255, 200), b.rect.inflate(6, 6), 3, border_radius=6)

class AudioSettingsScreen:
    def __init__(self, return_callback):
        self.return_callback = return_callback
        self.create_buttons()
    def create_buttons(self):
        self.buttons = []
        center_x = SCREEN_W // 2
        start_y = 200
        btn_w, btn_h = 300, 55
        spacing = 20
        self.buttons.append(Button(
            (center_x - btn_w // 2, start_y, btn_w, btn_h),
            f"Music: {'ON' if GAME_SETTINGS['music_on'] else 'OFF'}",
            self.toggle_music
        ))
        self.buttons.append(Button(
            (center_x - btn_w // 2, start_y + btn_h + spacing, btn_w, btn_h),
            f"SFX: {'ON' if GAME_SETTINGS['sfx_on'] else 'OFF'}",
            self.toggle_sfx
        ))
        vol_y = start_y + (btn_h + spacing) * 2
        self.buttons.append(Button((center_x - 130, vol_y, 60, 55), "-", self.decrease_volume, FONT_L))
        self.buttons.append(Button((center_x + 70, vol_y, 60, 55), "+", self.increase_volume, FONT_L))
        self.buttons.append(Button((center_x - 100, 500, 200, 55), "BACK", self.return_callback))
    def toggle_music(self):
        GAME_SETTINGS['music_on'] = not GAME_SETTINGS['music_on']
        update_background_music()
        self.create_buttons()
    def toggle_sfx(self):
        GAME_SETTINGS['sfx_on'] = not GAME_SETTINGS['sfx_on']
        self.create_buttons()
    def increase_volume(self):
        GAME_SETTINGS['volume'] = min(1.0, GAME_SETTINGS['volume'] + 0.1)
        update_background_music()
    def decrease_volume(self):
        GAME_SETTINGS['volume'] = max(0.0, GAME_SETTINGS['volume'] - 0.1)
        update_background_music()
    def handle_event(self, ev):
        for b in self.buttons:
            b.handle_event(ev)
    def draw(self, surf):
        if WALLPAPER_IMG:
            surf.blit(WALLPAPER_IMG, (0, 0))
        else:
            surf.fill(BG_COLOR)
        title = FONT_XL.render("AUDIO SETTINGS", True, TEXT_WHITE)
        surf.blit(title, (SCREEN_W // 2 - title.get_width() // 2, 80))
        for b in self.buttons:
            b.draw(surf)
        vol_percent = int(GAME_SETTINGS['volume'] * 100)
        vol_text = FONT_M.render(f"Volume: {vol_percent}%", True, TEXT_WHITE)
        center_x = SCREEN_W // 2
        vol_y = 200 + (55 + 20) * 2 + 15
        surf.blit(vol_text, (center_x - vol_text.get_width() // 2, vol_y))

class NameInputScreen:
    def __init__(self, start_game_callback, quit_callback):
        self.start_game = start_game_callback
        self.quit_callback = quit_callback
        self.p1_input = ""
        self.p2_input = ""
        self.active_field = 1
        self.max_chars = 10
        center_x = SCREEN_W // 2
        self.input_rects = {
            1: pygame.Rect(center_x - 300, 200, 600, 50),
            2: pygame.Rect(center_x - 300, 350, 600, 50)
        }
        self.start_button = Button((center_x - 100, 500, 200, 60), "GO!", self.on_start, FONT_L)
        self.back_button = Button((20, 20, 100, 40), "BACK", self.quit_callback, FONT_S)
    def on_start(self):
        global PLAYER_NAMES
        name1 = self.p1_input.strip() or "PLAYER 1"
        name2 = self.p2_input.strip() or "PLAYER 2"
        PLAYER_NAMES["left"] = name1.upper()
        PLAYER_NAMES["right"] = name2.upper()
        self.start_game()
    def handle_event(self, ev):
        self.start_button.handle_event(ev)
        self.back_button.handle_event(ev)
        if ev.type == pygame.MOUSEBUTTONDOWN:
            if self.input_rects[1].collidepoint(ev.pos):
                self.active_field = 1
            elif self.input_rects[2].collidepoint(ev.pos):
                self.active_field = 2
        if ev.type == pygame.KEYDOWN:
            current_input = self.p1_input if self.active_field == 1 else self.p2_input
            if ev.key == pygame.K_RETURN:
                if self.active_field == 1:
                    self.active_field = 2
                elif self.active_field == 2 and (self.p1_input or self.p2_input):
                    self.on_start()
            elif ev.key == pygame.K_BACKSPACE:
                current_input = current_input[:-1]
            elif len(current_input) < self.max_chars and (ev.unicode.isalnum() or ev.key == pygame.K_SPACE):
                current_input += ev.unicode.upper()
            if self.active_field == 1:
                self.p1_input = current_input
            else:
                self.p2_input = current_input
    def draw(self, surf):
        if WALLPAPER_IMG:
            surf.blit(WALLPAPER_IMG, (0, 0))
        else:
            surf.fill(BG_COLOR)
        title = FONT_XL.render("ENTER NAMES", True, TEXT_WHITE)
        surf.blit(title, (SCREEN_W // 2 - title.get_width() // 2, 100))
        for i in [1, 2]:
            rect = self.input_rects[i]
            input_text = self.p1_input if i == 1 else self.p2_input
            label = FONT_L.render(f"PLAYER {i}:", True, TEXT_WHITE)
            surf.blit(label, (rect.x, rect.y - 40))
            pygame.draw.rect(surf, (255, 255, 255), rect, border_radius=5)
            border_col = COLOR_P1 if self.active_field == i else WOOD_BORDER
            pygame.draw.rect(surf, border_col, rect, 3, border_radius=5)
            text_surface = FONT_L.render(input_text, True, TEXT_BROWN)
            surf.blit(text_surface, (rect.x + 10, rect.y + 10))
        self.start_button.draw(surf)
        self.back_button.draw(surf)

class LeaderboardScreen:
    def __init__(self, return_callback, quit_callback):
        self.return_callback = return_callback
        self.current_mode = 'PvBot'
        self.current_difficulty = 'EASY'
        self.leaderboard_data = load_leaderboard(self.current_mode)
        self.create_buttons()
    def create_buttons(self):
        btn_w = 120
        btn_h = 35
        gap = 20
        total_width = 2 * btn_w + gap
        center_x = SCREEN_W // 2
        start_x = center_x - total_width // 2
        self.buttons = [
            Button((start_x, 20, btn_w, btn_h), "PvBOT", lambda: self.set_mode('PvBOT'), FONT_S),
            Button((start_x + btn_w + gap, 20, btn_w, btn_h), "PvP", lambda: self.set_mode('PvP'), FONT_S),
            Button((center_x - 200, 60, btn_w, btn_h), "EASY", lambda: self.set_difficulty('EASY')),
            Button((center_x - 60, 60, btn_w, btn_h), "MEDIUM", lambda: self.set_difficulty('MID')),
            Button((center_x + 80, 60, btn_w, btn_h), "HARD", lambda: self.set_difficulty('HARD')),
            Button((20, 20, 100, 40), "BACK", self.return_callback, FONT_S)
        ]
    def set_mode(self, mode):
        self.current_mode = mode
        self.leaderboard_data = load_leaderboard(self.current_mode)
    def set_difficulty(self, diff):
        self.current_difficulty = diff
        self.leaderboard_data = load_leaderboard(self.current_mode)
    def handle_event(self, ev):
        for b in self.buttons:
            b.handle_event(ev)
    def draw(self, surf):
        if WALLPAPER_IMG:
            surf.blit(WALLPAPER_IMG, (0, 0))
        else:
            surf.fill(BG_COLOR)
        for b in self.buttons:
            b.draw(surf)
            if b.text == self.current_difficulty or (b.text == "MEDIUM" and self.current_difficulty == 'MID'):
                pygame.draw.rect(surf, (255, 255, 200), b.rect.inflate(4, 4), 3, border_radius=6)
        table_rect = pygame.Rect(100, 110, SCREEN_W - 200, SCREEN_H - 150)
        pygame.draw.rect(surf, (0, 0, 0, 150), table_rect, border_radius=10)
        scores = self.leaderboard_data.get(self.current_difficulty, [])
        header_font = FONT_L
        y_pos = 130
        surf.blit(header_font.render("RANK", True, TEXT_WHITE), (130, y_pos))
        surf.blit(header_font.render("NAME", True, TEXT_WHITE), (280, y_pos))
        surf.blit(header_font.render("TIME (s)", True, TEXT_WHITE), (580, y_pos))
        surf.blit(header_font.render("DATE", True, TEXT_WHITE), (780, y_pos))
        if self.current_mode == 'PvP':
            surf.blit(header_font.render("WINNER", True, TEXT_WHITE), (1000, y_pos))
        pygame.draw.line(surf, TEXT_WHITE, (120, y_pos + 40), (SCREEN_W - 120, y_pos + 40), 2)
        score_font = FONT_M
        y_start = 180
        if not scores:
            no_score = FONT_L.render("NO SCORES YET", True, (200, 200, 200))
            surf.blit(no_score, (SCREEN_W // 2 - no_score.get_width() // 2, y_start))
            return
        for i, score in enumerate(scores):
            y = y_start + i * 45
            if y > SCREEN_H - 50:
                break
            surf.blit(score_font.render(str(i + 1), True, TEXT_WHITE), (140, y))
            surf.blit(score_font.render(score.get('name', 'N/A'), True, TEXT_WHITE), (280, y))
            time_val = score.get('time')
            time_text = f"{time_val:.2f}" if time_val is not None else "N/A"
            surf.blit(score_font.render(time_text, True, TEXT_WHITE), (580, y))
            surf.blit(score_font.render(score['date'].split(' ')[0], True, TEXT_WHITE), (780, y))
            if self.current_mode == 'PvP':
                winner = score.get('winner', '—')
                win_color = COLOR_P1 if winner == score.get('name') else TEXT_WHITE
                surf.blit(score_font.render(winner, True, win_color), (1000, y))


class GameOverScreen:
    def __init__(self, reason, player_name=None, p1_name=None, p2_name=None, p1_score=0, p2_score=0, return_callback=None):
        self.reason = reason
        self.player_name = player_name
        self.p1_name = p1_name
        self.p2_name = p2_name
        self.p1_score = p1_score
        self.p2_score = p2_score
        self.return_callback = return_callback
        center_x = SCREEN_W // 2
        self.back_button = Button((center_x - 120, SCREEN_H - 160, 240, 55), "MAIN MENU", return_callback, FONT_L)
    def handle_event(self, ev):
        self.back_button.handle_event(ev)
    def draw(self, surf):
        if WALLPAPER_IMG:
            surf.blit(WALLPAPER_IMG, (0, 0))
        else:
            surf.fill(BG_COLOR)
        overlay = pygame.Surface((SCREEN_W, SCREEN_H), pygame.SRCALPHA)
        overlay.fill(BLACK_TRANSPARENT)
        surf.blit(overlay, (0, 0))
        if self.reason == 'lose':
            title = FONT_XL.render("GAME OVER", True, COLOR_P2)
            subtitle = FONT_L.render("The BOT was faster!", True, TEXT_WHITE)
            surf.blit(title, (SCREEN_W // 2 - title.get_width() // 2, 150))
            surf.blit(subtitle, (SCREEN_W // 2 - subtitle.get_width() // 2, 230))
        elif self.reason == 'pvp':
            trophy = FONT_XL.render("WINNER!", True, (255, 215, 0))
            surf.blit(trophy, (SCREEN_W // 2 - trophy.get_width() // 2, 120))
            winner_name = self.p1_name if self.p1_score > self.p2_score else self.p2_name
            win_txt = FONT_XL.render(winner_name, True, COLOR_P1)
            win_shadow = FONT_XL.render(winner_name, True, (0, 0, 0))
            surf.blit(win_shadow, (SCREEN_W // 2 - win_txt.get_width() // 2 + 3, 200 + 3))
            surf.blit(win_txt, (SCREEN_W // 2 - win_txt.get_width() // 2, 200))
            subtitle = FONT_L.render("WINS THE TUG OF WAR!", True, TEXT_WHITE)
            surf.blit(subtitle, (SCREEN_W // 2 - subtitle.get_width() // 2, 280))
            score_str = f"{self.p1_score} – {self.p2_score}"
            score_txt = FONT_L.render(score_str, True, TEXT_WHITE)
            surf.blit(score_txt, (SCREEN_W // 2 - score_txt.get_width() // 2, 350))
            label = FONT_S.render("Final Score", True, (200, 200, 200))
            surf.blit(label, (SCREEN_W // 2 - label.get_width() // 2, 390))
        self.back_button.draw(surf)
