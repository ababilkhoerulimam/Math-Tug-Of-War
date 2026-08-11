import pygame
import random
import operator
import sys
import os
import json
import time
import math
from fractions import Fraction
from src.config import *

def terminate_program():
    pygame.quit()
    sys.exit()

def load_leaderboard(mode='PvBot'):
    filename = LEADERBOARD_FILE_PVP if mode == 'PvP' else LEADERBOARD_FILE_PVBOT
    if not os.path.exists(filename):
        return {'EASY': [], 'MID': [], 'HARD': []}
    try:
        with open(filename, 'r') as f:
            return json.load(f)
    except:
        return {'EASY': [], 'MID': [], 'HARD': []}

def save_leaderboard(data, mode='PvBot'):
    filename = LEADERBOARD_FILE_PVP if mode == 'PvP' else LEADERBOARD_FILE_PVBOT
    try:
        with open(filename, 'w') as f:
            json.dump(data, f, indent=4)
    except:
        pass

def add_score(player_name, session_time, difficulty, mode='PvBot', winner_name=None):
    leaderboard = load_leaderboard(mode)
    new_score = {
        'name': player_name,
        'time': round(session_time / 1000, 2),
        'date': time.strftime("%Y-%m-%d %H:%M:%S")
    }
    if mode == 'PvP' and winner_name:
        new_score['winner'] = winner_name
    if difficulty not in leaderboard:
        leaderboard[difficulty] = []
    leaderboard[difficulty].append(new_score)
    leaderboard[difficulty].sort(key=lambda x: x['time'])
    leaderboard[difficulty] = leaderboard[difficulty][:10]
    save_leaderboard(leaderboard, mode)

def _generate_integer_question(max_val):
    ops = [('+', operator.add), ('-', operator.sub), ('*', operator.mul)]
    op_sym, op_func = random.choice(ops)
    num1 = random.randint(5, max_val)
    num2 = random.randint(1, max_val // 2)
    if op_sym == '-' and num2 > num1:
        num1, num2 = num2, num1
    return f"{num1} {op_sym} {num2} = ?", str(op_func(num1, num2))

def _generate_derivative_question():
    a = random.randint(2, 5)
    b = random.randint(1, 10)
    val = random.randint(1, 5)
    question = f"d/dx ({a}x² + {b}x) | x={val}"
    ans = (2 * a * val) + b
    return question, str(ans)

def _generate_factorial_question():
    n = random.randint(4, 6)
    if random.choice([True, False]):
        question = f"{n}! - {n-1}!"
        ans = math.factorial(n) - math.factorial(n-1)
    else:
        question = f"{n}! / {n-2}!"
        ans = int(math.factorial(n) / math.factorial(n-2))
    return question, str(ans)

def _generate_modulo_question():
    a = random.randint(50, 200)
    b = random.randint(3, 15)
    question = f"{a} mod {b} = ?"
    ans = a % b
    return question, str(ans)

def _generate_fraction_question():
    ops = [('+', operator.add), ('-', operator.sub)]
    op_sym, op_func = random.choice(ops)
    p1 = Fraction(random.randint(1, 5), random.randint(2, 6))
    p2 = Fraction(random.randint(1, 5), random.randint(2, 6))
    if op_sym == '-' and p2 > p1:
        p1, p2 = p2, p1
    jawaban_obj = op_func(p1, p2).limit_denominator()
    return f"{p1} {op_sym} {p2} = ?", str(jawaban_obj)

def _generate_limit_question():
    a = random.randint(2, 5)
    m = random.randint(2, 4)
    c = random.randint(1, 10)
    op = random.choice(['+', '-'])
    question = f"lim x→{a} ({m}x {op} {c}) = ?"
    if op == '+':
        ans = m * a + c
    else:
        ans = m * a - c
    return question, str(ans)

def _generate_integral_question():
    tipe = random.choice([1, 2])
    if tipe == 1:
        upper = random.randint(2, 9)
        question = f"∫(0→{upper}) 2x dx = ?"
        ans = upper ** 2
    else:
        upper = random.randint(2, 5)
        question = f"∫(0→{upper}) 3x² dx = ?"
        ans = upper ** 3
    return question, str(ans)

def _generate_root_question():
    base_sq = random.randint(3, 10)
    bil_kuadrat = base_sq ** 2
    base_cube = random.randint(2, 5)
    bil_kubik = base_cube ** 3
    if random.choice([True, False]):
        return f"√{bil_kuadrat} + 3√{bil_kubik} = ?", str(base_sq + base_cube)
    else:
        if base_sq > base_cube:
            return f"√{bil_kuadrat} - 3√{bil_kubik} = ?", str(base_sq - base_cube)
        else:
            return f"3√{bil_kubik} - √{bil_kuadrat} = ?", str(base_cube - base_sq)

def generate_mixed_question(difficulty):
    if difficulty == 'EASY':
        return _generate_integer_question(max_val=20)
    elif difficulty == 'MID':
        return random.choice([lambda: _generate_integer_question(max_val=50), _generate_fraction_question])()
    elif difficulty == 'HARD':
        return random.choice([
            lambda: _generate_integer_question(max_val=100),
            _generate_fraction_question,
            _generate_root_question,
            _generate_limit_question,
            _generate_integral_question
        ])()
    elif difficulty == 'NIGHTMARE':
        return random.choice([
            _generate_root_question,
            _generate_limit_question,
            _generate_integral_question,
            _generate_derivative_question,
            _generate_factorial_question,
            _generate_modulo_question
        ])()
    else:
        return _generate_integer_question(max_val=30)
