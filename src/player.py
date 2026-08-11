from src.config import *

class PlayerState:
    def __init__(self, side):
        self.side = side
        self.current_input = ""
        self.last_answer_time = 0
        self.correct_count = 0
    def reset_input(self):
        self.current_input = ""
