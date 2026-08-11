import pygame
import random
from src.config import *
from src.assets import *
from src.utils import *
from src.player import PlayerState
from src.ui import Button, terminate_program

class GameplaySettingsPanel:
    def __init__(self, game_instance, quit_callback):
        self.game = game_instance
        self.quit_callback = quit_callback
        self.is_visible = False
        self.create_buttons()
    def create_buttons(self):
        def increase_target():
            global TARGET_PULL
            TARGET_PULL = min(20, TARGET_PULL + 1)
            self.game.check_winner()
        def decrease_target():
            global TARGET_PULL
            TARGET_PULL = max(3, TARGET_PULL - 1)
            self.game.check_winner()
        start_x = SCREEN_W - 245
        self.buttons = [
            Button((start_x, 120, 95, 36), "Target -", decrease_target, FONT_S),
            Button((start_x + 100, 120, 95, 36), "Target +", increase_target, FONT_S),
            Button((start_x, 170, 200, 30), "BACK TO MENU", self.quit_callback, FONT_S),
            Button((start_x, 208, 200, 30), "EXIT APP", terminate_program, FONT_S)
        ]
    def handle_event(self, ev):
        if self.is_visible:
            for b in self.buttons:
                b.handle_event(ev)
    def draw(self, surf):
        if self.is_visible:
            if not self.buttons:
                return
            button_y_top = min(b.rect.y for b in self.buttons)
            button_y_bottom = max(b.rect.y + b.rect.height for b in self.buttons)
            padding_top = 10
            padding_bottom = 10
            panel_height = button_y_bottom - button_y_top + padding_top + padding_bottom
            panel_x = SCREEN_W - 260
            panel_y = button_y_top - padding_top
            panel_rect = pygame.Rect(panel_x, panel_y, 230, panel_height)
            pygame.draw.rect(surf, (240, 240, 240), panel_rect, border_radius=10)
            pygame.draw.rect(surf, WOOD_BORDER, panel_rect, 3, border_radius=10)
            for b in self.buttons:
                b.draw(surf)

class Game:
    def __init__(self, difficulty, mode, quit_callback):
        self.q_start_time = 0
        self.position = 0
        self.difficulty = difficulty
        self.mode = mode
        self.left = PlayerState('left')
        self.right = PlayerState('right')
        self.left_label = PLAYER_NAMES["left"]
        self.right_label = PLAYER_NAMES["right"] if mode == 'PvP' else 'BOT'
        self.quit_callback = quit_callback
        self.bot_active = (mode == 'PvBot')
        self.countdown_active = True
        self.countdown_start_time = pygame.time.get_ticks()
        self.question_text = ""
        self.correct_answer = ""
        self.game_start_time = 0
        self.winner = None
        self.game_over_reason = None
        play_sfx(SOUND_COUNTDOWN)
        self.timer_paused = False
        self.pause_start_time = 0
        self.paused_remaining_time = None
        self.create_keypads()
        self.generate_question()
        self.settings_panel = GameplaySettingsPanel(self, self.quit_callback)
        right_label_x = SCREEN_W - 220
        self.reset_button = Button((right_label_x, 70, 100, 35), "Reset", self.reset_game_from_button, FONT_S)
        self.settings_button = Button((right_label_x + 110, 70, 50, 35), "Opt", self.toggle_settings, FONT_S)
    def reset_game_from_button(self):
        self.position = 0
        self.left = PlayerState('left')
        self.right = PlayerState('right')
        self.winner = None
        self.game_over_reason = None
        self.countdown_active = True
        self.countdown_start_time = pygame.time.get_ticks()
        self.game_start_time = 0
        play_sfx(SOUND_COUNTDOWN)
        self.generate_question()
    def toggle_settings(self):
        self.settings_panel.is_visible = not self.settings_panel.is_visible
        now = pygame.time.get_ticks()
        if self.settings_panel.is_visible:
            if self.q_start_time > 0 and not self.timer_paused:
                elapsed = now - self.q_start_time
                self.paused_remaining_time = self.time_limit - elapsed
                self.timer_paused = True
        else:
            if self.timer_paused and self.q_start_time > 0:
                self.q_start_time = now - (self.time_limit - self.paused_remaining_time)
                self.timer_paused = False
                self.paused_remaining_time = None
    def set_bot_answer_time(self):
        base_time = TIME_PER_QUESTION * 1000
        if self.difficulty == 'NIGHTMARE':
            delay_start = random.randint(int(0.2 * base_time), int(0.4 * base_time))
            self.bot_typing_delay = random.randint(250, 450)
        elif self.difficulty == 'HARD':
            delay_start = random.randint(int(0.2 * base_time), int(0.4 * base_time))
            self.bot_typing_delay = random.randint(100, 200)
        elif self.difficulty == 'MID':
            delay_start = random.randint(int(0.4 * base_time), int(0.7 * base_time))
            self.bot_typing_delay = random.randint(200, 350)
        else:
            delay_start = random.randint(int(0.6 * base_time), int(0.9 * base_time))
            self.bot_typing_delay = random.randint(350, 500)
        self.bot_answer_time = self.q_start_time + delay_start
        self.bot_answer_string = str(self.correct_answer)
        self.bot_char_index = 0
    def create_keypads(self):
        pad_w, pad_h = 180, 220
        left_x = 40
        right_x = SCREEN_W - pad_w - 150
        y0 = SCREEN_H - pad_h - 30
        self.buttons = []
        def make_num_callback(player, digit):
            return lambda: self.on_digit(player, str(digit))
        for side, x in [('left', left_x), ('right', right_x)]:
            if side == 'right' and self.mode == 'PvBot':
                continue
            digits = [('7', 7), ('8', 8), ('9', 9), ('/', '/'), ('4', 4), ('5', 5), ('6', 6), ('C', 'C'),
                     ('1', 1), ('2', 2), ('3', 3), ('.', '.')]
            col = 0
            row = 0
            btn_w = 52
            btn_h = 48
            spacing = 6
            for i, (label, value) in enumerate(digits):
                bx = x + col * (btn_w + spacing)
                by = y0 + row * (btn_h + spacing)
                def make_cb(val=value, sd=side):
                    if val == 'C':
                        return lambda: self.clear_input(sd)
                    elif val == '.':
                        return lambda: self.on_decimal(sd)
                    elif val == '/':
                        return lambda: self.on_digit(sd, '/')
                    else:
                        return make_num_callback(sd, val)
                self.buttons.append(Button((bx, by, btn_w, btn_h), str(label), make_cb(), FONT_M))
                col += 1
                if col > 3:
                    col = 0
                    row += 1
            ok_x = x + 2 * (btn_w + spacing)
            ok_y = y0 + 3 * (btn_h + spacing)
            self.buttons.append(Button((ok_x, ok_y, btn_w * 2 + spacing, btn_h), "ENTER", lambda s=side: self.submit_input(s), FONT_S))
    def generate_question(self):
        self.question_text, self.correct_answer = generate_mixed_question(self.difficulty)
        self.q_start_time = pygame.time.get_ticks()
        self.time_limit = TIME_PER_QUESTION * 1000
        self.left.reset_input()
        self.right.reset_input()
        if self.bot_active and not self.countdown_active:
            self.set_bot_answer_time()
    def on_digit(self, side, digit_char):
        p = self.left if side == 'left' else self.right
        if len(p.current_input) >= 6:
            return
        p.current_input += digit_char
    def on_decimal(self, side):
        p = self.left if side == 'left' else self.right
        if '.' not in p.current_input:
            p.current_input += '.'
    def clear_input(self, side):
        (self.left if side == 'left' else self.right).reset_input()
    def submit_input(self, side, is_bot=False):
        p = self.left if side == 'left' else self.right
        if not is_bot and p.current_input == "":
            return
        input_val = p.current_input
        correct_val = self.correct_answer
        is_correct = False
        try:
            if '/' in correct_val:
                correct_frac = Fraction(correct_val)
                try:
                    user_frac = Fraction(input_val).limit_denominator()
                    if user_frac == correct_frac:
                        is_correct = True
                except:
                    try:
                        if abs(float(input_val) - float(correct_frac)) < 0.001:
                            is_correct = True
                    except:
                        pass
            else:
                try:
                    if abs(float(input_val) - float(correct_val)) < 0.001:
                        is_correct = True
                except:
                    pass
        except:
            pass
        if is_correct:
            move_amount = 1
            if side == 'left':
                self.position -= move_amount
            else:
                self.position += move_amount
            p.correct_count += 1
            play_sfx(SOUND_CORRECT)
            if self.bot_active:
                self.bot_answer_string = ""
                self.bot_char_index = 0
                self.right.reset_input()
            if abs(self.position) >= TARGET_PULL:
                self.check_winner()
                return
            self.generate_question()
        else:
            if not is_bot:
                play_sfx(SOUND_WRONG)
            p.reset_input()
            self.check_winner()
    def check_winner(self):
        if self.settings_panel.is_visible:
            return
        if abs(self.position) >= TARGET_PULL:
            self.winner = self.left_label if self.position <= -TARGET_PULL else self.right_label
            session_time = (pygame.time.get_ticks() - self.game_start_time) if self.game_start_time else 0
            if self.mode == 'PvBot':
                if self.winner == self.left_label:
                    self.game_over_reason = 'win'
                    add_score(self.left_label, session_time, self.difficulty, mode='PvBot')
                    play_win_sound()
                    if hasattr(self, 'show_game_over_callback'):
                        self.show_game_over_callback('win')
                else:
                    self.game_over_reason = 'lose'
                    play_lose_sound()
                    if hasattr(self, 'show_game_over_callback'):
                        self.show_game_over_callback('lose')
            else:
                add_score(self.left_label, session_time, self.difficulty,
                         mode='PvP', winner_name=self.winner)
                add_score(self.right_label, session_time, self.difficulty,
                         mode='PvP', winner_name=self.winner)
                play_win_sound()
                if hasattr(self, 'show_game_over_callback'):
                    self.show_game_over_callback(
                        self.left_label, self.right_label,
                        self.left.correct_count, self.right.correct_count
                    )
    def update(self, dt):
        now = pygame.time.get_ticks()
        if self.settings_panel.is_visible or self.winner:
            return
        if self.countdown_active:
            if now - self.countdown_start_time > 3500:
                self.countdown_active = False
                self.q_start_time = now
                self.game_start_time = now
                if self.bot_active:
                    self.set_bot_answer_time()
            return
        if self.bot_active:
            if (self.bot_char_index < len(self.bot_answer_string) and
                now >= self.bot_answer_time):
                char = self.bot_answer_string[self.bot_char_index]
                self.right.current_input += char
                self.bot_char_index += 1
                self.bot_answer_time = now + self.bot_typing_delay
            elif (self.bot_char_index > 0 and
                  self.bot_char_index == len(self.bot_answer_string)):
                self.submit_input('right', is_bot=True)
        if (self.mode == 'PvP' and
            self.q_start_time > 0 and
            now - self.q_start_time > self.time_limit):
            play_sfx(SOUND_TIMEOUT)
            if self.position >= 0:
                self.position -= 1
            else:
                self.position += 1
            self.generate_question()
            self.check_winner()
    def draw(self, surf):
        if INGAME_WALLPAPER_IMG:
            surf.blit(INGAME_WALLPAPER_IMG, (0, 0))
        else:
            draw_grid_background(surf)
        mid_x = SCREEN_W // 2
        rope_y = SCREEN_H // 2 - 10
        if not self.countdown_active:
            left_label = FONT_L.render(self.left_label, True, COLOR_P1)
            right_label = FONT_L.render(self.right_label, True, COLOR_P2)
            surf.blit(left_label, (60, 20))
            surf.blit(right_label, (SCREEN_W - 60 - right_label.get_width(), 20))
            score_txt = f"{self.left.correct_count} - {self.right.correct_count}"
            score_s = FONT_XL.render(score_txt, True, (0, 0, 0))
            score_m = FONT_XL.render(score_txt, True, TEXT_WHITE)
            s_x = mid_x - score_m.get_width() // 2
            s_y = 20
            surf.blit(score_s, (s_x + 3, s_y + 3))
            surf.blit(score_m, (s_x, s_y))
            qtxt_main = FONT_XL.render(self.question_text, True, (0, 0, 0))
            surf.blit(qtxt_main, (SCREEN_W // 2 - qtxt_main.get_width() // 2 + 2, 182))
            qtxt_main = FONT_XL.render(self.question_text, True, TEXT_WHITE)
            surf.blit(qtxt_main, (SCREEN_W // 2 - qtxt_main.get_width() // 2, 180))
        for b in self.buttons:
            b.draw(surf)
        self.reset_button.draw(surf)
        self.settings_button.draw(surf)
        left_inp_txt = FONT_L.render(self.left.current_input or "0", True, TEXT_BROWN)
        right_inp_txt = FONT_L.render(self.right.current_input or "0", True, TEXT_BROWN)
        surf.blit(left_inp_txt, (60, SCREEN_H - 290))
        surf.blit(right_inp_txt, (SCREEN_W - 160, SCREEN_H - 290))
        if self.q_start_time > 0:
            if self.timer_paused and self.paused_remaining_time is not None:
                rem = max(0, int(self.paused_remaining_time / 1000))
            else:
                elapsed = pygame.time.get_ticks() - self.q_start_time
                rem = max(0, int((self.time_limit - elapsed) / 1000))
        else:
            rem = TIME_PER_QUESTION
        timer_txt = FONT_M.render(f"Time: {rem}s", True, COLOR_P2 if rem <= 5 else TEXT_BROWN)
        surf.blit(timer_txt, (SCREEN_W // 2 - timer_txt.get_width() // 2, SCREEN_H - 320))
        rope_center_x = SCREEN_W // 2 + int(self.position * 18)
        if ROPE_IMG:
            rope_rect = ROPE_IMG.get_rect()
            rope_rect.center = (rope_center_x, rope_y)
            surf.blit(ROPE_IMG, rope_rect)
        else:
            pygame.draw.line(surf, (150, 100, 50), (0, rope_y), (SCREEN_W, rope_y), 10)
            pygame.draw.circle(surf, COLOR_ROPE_DETAIL, (rope_center_x, rope_y), 15)
        if INDICATOR_IMG:
            ind_rect = INDICATOR_IMG.get_rect()
            ind_rect.center = (rope_center_x, rope_y)
            surf.blit(INDICATOR_IMG, ind_rect)
        if TARGET_LINE_IMG:
            offset_dist = TARGET_PULL * 18
            img_width = TARGET_LINE_IMG.get_width()
            img_height = TARGET_LINE_IMG.get_height()
            target_y = rope_y - (img_height // 2)
            surf.blit(TARGET_LINE_IMG, (mid_x - offset_dist - (img_width // 2), target_y))
            surf.blit(TARGET_LINE_IMG, (mid_x + offset_dist - (img_width // 2), target_y))
        else:
            pygame.draw.line(surf, COLOR_P1, (mid_x - TARGET_PULL * 18, 0), (mid_x - TARGET_PULL * 18, SCREEN_H), 4)
            pygame.draw.line(surf, COLOR_P2, (mid_x + TARGET_PULL * 18, 0), (mid_x + TARGET_PULL * 18, SCREEN_H), 4)
        if PLAYER_LEFT_IMG:
            left_char_x = 60
            left_char_y = rope_y - (PLAYER_LEFT_IMG.get_height() // 2) - 30
            surf.blit(PLAYER_LEFT_IMG, (left_char_x, left_char_y))
        else:
            pygame.draw.ellipse(surf, COLOR_P1, (20, rope_y - 40, 80, 80))
        if PLAYER_RIGHT_IMG:
            right_char_x = SCREEN_W - 60 - PLAYER_RIGHT_IMG.get_width()
            right_char_y = rope_y - (PLAYER_RIGHT_IMG.get_height() // 2) - 30
            surf.blit(PLAYER_RIGHT_IMG, (right_char_x, right_char_y))
        else:
            pygame.draw.ellipse(surf, COLOR_P2, (SCREEN_W - 100, rope_y - 40, 80, 80))
        self.settings_panel.draw(surf)
        if self.countdown_active:
            overlay = pygame.Surface((SCREEN_W, SCREEN_H), pygame.SRCALPHA)
            overlay.fill(BLACK_TRANSPARENT)
            surf.blit(overlay, (0, 0))
            now = pygame.time.get_ticks()
            elapsed = now - self.countdown_start_time
            seconds = 3 - int(elapsed / 1000)
            if seconds > 0:
                text = str(seconds)
                col = (255, 255, 255)
            elif elapsed < 3500:
                text = "GO!"
                col = COLOR_P1
            else:
                text = ""
            if text:
                cd_txt = FONT_XL.render(text, True, col)
                scale_factor = 3 if seconds > 0 else 4
                cd_txt_large = pygame.transform.scale(cd_txt, (cd_txt.get_width() * scale_factor, cd_txt.get_height() * scale_factor))
                surf.blit(cd_txt_large, (SCREEN_W // 2 - cd_txt_large.get_width() // 2, SCREEN_H // 2 - cd_txt_large.get_height() // 2))
        if self.winner:
            overlay = pygame.Surface((SCREEN_W, SCREEN_H), pygame.SRCALPHA)
            overlay.fill(BLACK_TRANSPARENT)
            surf.blit(overlay, (0, 0))
            if self.game_over_reason == 'lose':
                msg_txt = "YOU LOSE!"
                col = COLOR_P2
            else:
                msg_txt = f"{self.winner} WINS!"
                col = COLOR_P1
            win_txt = FONT_XL.render(msg_txt, True, col)
            surf.blit(win_txt, (SCREEN_W // 2 - win_txt.get_width() // 2, SCREEN_H // 2 - 60))
            rst_txt = FONT_M.render("Press Reset to play again", True, TEXT_WHITE)
            surf.blit(rst_txt, (SCREEN_W // 2 - rst_txt.get_width() // 2, SCREEN_H // 2 + 20))
