"""
World Cup 2026 Simulator - Team 
Student Name: yasin ashari
Student ID: 404130343
"""

import random
import numpy as np


# کلاس Team - نمایش و مدیریت اطلاعات یک تیم فوتبال
# این کلاس شامل مشخصات تیم (نام، حمله، دفاع، رتبه)،
# عملیات شبیه‌سازی مسابقه (گل‌زنی، وقت اضافه، پنالتی)
# و مدیریت آمار مسابقات (گل زده، خورده، امتیاز، برد و ...) است.
class Team:
    """این کلاس یه تیم فوتبال رو نمایش می‌ده. هر تیم ویژگی‌هایی مثل نام، قدرت حمله، قدرت دفاع و رتبه داره."""

    def __init__(self, name, attack, defense, rank):
        self.name = name
        self.attack = attack
        self.defense = defense
        self.rank = rank
        self.reset_stats()
        self.group = ""

    def reset_stats(self):
        """آمار تیم رو صفر می‌کنه - برای شروع یه تورنمنت جدید"""
        self.goals_for = 0
        self.goals_against = 0
        self.points = 0
        self.wins = 0
        self.draws = 0
        self.losses = 0

    def goal_difference(self):
        """تفاضل گل رو برمی‌گردونه: گل زده منهای گل خورده"""
        return self.goals_for - self.goals_against

    def simulate_match(self, opponent, is_knockout=False):
        """
        یه مسابقه بین این تیم و حریفش شبیه‌سازی می‌کنه.
        برمی‌گردونه: (گل‌های خودمون، گل‌های حریف، برنده)
        is_knockout: True اگه مرحله حذفی باشه (مساوی ممنوع)
        """
        result = self._simulate_match_with_details(opponent, is_knockout)
        return result['goals1'], result['goals2'], result['winner']

    def _simulate_match_with_details(self, opponent, is_knockout=False):
        """شبیه‌سازی مسابقه با جزئیات کامل"""
        # محاسبه تعداد گل عادی (90 دقیقه)
        lam1 = (self.attack / 100) * 1.5 + (1 - opponent.defense / 100) * 0.8
        lam2 = (opponent.attack / 100) * 1.5 + (1 - self.defense / 100) * 0.8

        goals1 = np.random.poisson(lam1)
        goals2 = np.random.poisson(lam2)

        went_to_penalties = False
        pen1 = pen2 = 0

        # اگه مساوی شد و مرحله حذفیه، وقت اضافه و پنالتی
        if is_knockout and goals1 == goals2:
            # وقت اضافه: 30 دقیقه
            lam1_et = lam1 * (30 / 90)
            lam2_et = lam2 * (30 / 90)
            goals1 += np.random.poisson(lam1_et)
            goals2 += np.random.poisson(lam2_et)

            # اگه هنوز مساویه، پنالتی
            if goals1 == goals2:
                went_to_penalties = True
                winner, pen1, pen2 = self._penalty_shootout_with_details(opponent)
                return {
                    'goals1': goals1, 'goals2': goals2, 'winner': winner,
                    'went_to_penalties': went_to_penalties,
                    'penalties1': pen1, 'penalties2': pen2
                }

        # تعیین برنده
        if goals1 > goals2:
            winner = self
        elif goals2 > goals1:
            winner = opponent
        else:
            winner = None

        return {
            'goals1': goals1, 'goals2': goals2, 'winner': winner,
            'went_to_penalties': went_to_penalties,
            'penalties1': pen1, 'penalties2': pen2
        }

    def _penalty_shootout_with_details(self, opponent):
        """ضربات پنالتی رو شبیه‌سازی می‌کنه. برمی‌گردونه: (برنده, گل‌های خودمون, گل‌های حریف)"""
        p_self = max(0.6, min(0.9, 0.75 + (self.attack - opponent.defense) / 250))
        p_opp = max(0.6, min(0.9, 0.75 + (opponent.attack - self.defense) / 250))

        pen1 = pen2 = 0
        for i in range(5):
            pen1 += 1 if random.random() < p_self else 0
            pen2 += 1 if random.random() < p_opp else 0
            remaining = 4 - i
            if pen1 > pen2 + remaining:
                return self, pen1, pen2
            if pen2 > pen1 + remaining:
                return opponent, pen1, pen2

        while pen1 == pen2:
            pen1 += 1 if random.random() < p_self else 0
            pen2 += 1 if random.random() < p_opp else 0

        return (self if pen1 > pen2 else opponent), pen1, pen2

    def __str__(self):
        return f"{self.name} (A:{self.attack}, D:{self.defense}, R:{self.rank})"