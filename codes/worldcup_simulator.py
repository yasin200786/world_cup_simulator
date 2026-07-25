"""
World Cup 2026 Simulator - Simulator 
Student Name: yasin ashari
Student ID: 404130343
"""

import csv
import random
import os
from collections import defaultdict

from team_class import Team
from Group_class import Group
from Knockout_class import KnockoutStage
from Match_class import Match


# کلاس WorldCupSimulator - مدیریت کل فرآیند جام جهانی
# این کلاس وظیفه‌ی بارگذاری تیم‌ها از فایل، قرعه‌کشی گروه‌ها،
# اجرای مرحله گروهی، ساخت براکت حذفی، اجرای مراحل حذفی،
# شبیه‌سازی کامل تورنمنت و محاسبه درصد قهرمانی تیم‌ها را بر عهده دارد
class WorldCupSimulator:
    """این کلاس کل تورنمنت جام جهانی رو مدیریت می‌کنه."""

    def __init__(self):
        self.teams = []
        self.groups = []
        self.last_bracket = {}  # برای نمایش براکت
        self.champion = None
        self.round_of_16 = self.quarterfinals = self.semifinals = self.final = None

    def load_teams_from_csv(self, filename):
        """تیم‌ها رو از فایل CSV می‌خونه."""
        if not os.path.exists(filename):
            raise FileNotFoundError(f"File '{filename}' not found!")

        self.teams = []
        with open(filename, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                self.teams.append(Team(
                    name=row['name'],
                    attack=int(row['attack']),
                    defense=int(row['defense']),
                    rank=int(row['rank'])
                ))
        print(f"{len(self.teams)} teams loaded successfully.")

    def seed_and_draw_groups(self):
        """
        قرعه‌کشی گروه‌ها بر اساس سیدبندی (تصادفی در هر سید).
        هر سید شامل ۸ تیم است که به‌صورت تصادفی به ۸ گروه تخصیص می‌یابند.
        """
        if len(self.teams) != 32:
            raise ValueError("Number of teams must be 32!")

        sorted_teams = sorted(self.teams, key=lambda t: t.rank)
        # تقسیم به چهار سید
        seeds = [sorted_teams[i*8:(i+1)*8] for i in range(4)]

        # برای هر سید، لیست را به‌هم می‌زنیم و سپس به گروه‌ها اختصاص می‌دهیم
        groups = [Group(chr(65 + i), []) for i in range(8)]

        for seed in seeds:
            random.shuffle(seed)  # تصادفی کردن ترتیب تیم‌های آن سید
            for i, team in enumerate(seed):
                groups[i].teams.append(team)
                team.group = groups[i].name

        self.groups = groups
        print("\n--- Group Draw ---")
        for g in groups:
            print(f"Group {g.name}: " + ", ".join([t.name for t in g.teams]))

    def run_group_stage(self):
        """مرحله گروهی رو برگزار می‌کنه و جدول‌ها رو نمایش می‌ده."""
        if not self.groups:
            raise ValueError("Please do group draw first!")

        print("\n" + "=" * 60)
        print("GROUP STAGE")
        print("=" * 60)

        for group in self.groups:
            group.play_all_matches()
            group.print_standings()

    def setup_knockout_bracket(self):
        """براکت حذفی رو بر اساس نتایج گروه‌ها تنظیم می‌کنه."""
        if not self.groups:
            raise ValueError("Please run group stage first!")

        # جفت‌سازی یک‌هشتم نهایی
        pairings = [
            (0, 0, 1, 1), (2, 0, 3, 1), (4, 0, 5, 1), (6, 0, 7, 1),
            (1, 0, 0, 1), (3, 0, 2, 1), (5, 0, 4, 1), (7, 0, 6, 1)
        ]

        matches = []
        for g1, p1, g2, p2 in pairings:
            team1 = self.groups[g1].advance_teams()[p1]
            team2 = self.groups[g2].advance_teams()[p2]
            matches.append(Match(team1, team2, is_knockout=True))

        self.round_of_16 = KnockoutStage("Round of 16", matches)

    def run_knockout_stage(self):
        """تمام مراحل حذفی رو اجرا می‌کنه."""
        if self.round_of_16 is None:
            raise ValueError("Knockout bracket not set up!")

        # یک‌هشتم
        self.round_of_16.play_round()
        self.round_of_16.display_results()
        w = self.round_of_16.get_winners()

        # یک‌چهارم
        self.quarterfinals = KnockoutStage(
            "Quarterfinals",
            [Match(w[i], w[i + 1], is_knockout=True) for i in range(0, 8, 2)]
        )
        self.quarterfinals.play_round()
        self.quarterfinals.display_results()
        w = self.quarterfinals.get_winners()

        # نیمه‌نهایی
        self.semifinals = KnockoutStage(
            "Semifinals",
            [Match(w[0], w[1], is_knockout=True), Match(w[2], w[3], is_knockout=True)]
        )
        self.semifinals.play_round()
        self.semifinals.display_results()
        w = self.semifinals.get_winners()

        # فینال
        self.final = KnockoutStage(
            "Final",
            [Match(w[0], w[1], is_knockout=True)]
        )
        self.final.play_round()
        self.final.display_results()
        self.champion = self.final.get_winners()[0] if self.final.get_winners() else None

        # ذخیره براکت برای نمایش
        self.last_bracket = {
            "Round of 16": self.round_of_16,
            "Quarterfinals": self.quarterfinals,
            "Semifinals": self.semifinals,
            "Final": self.final
        }

        print(f"\n🏆 Champion: {self.champion.name if self.champion else 'Unknown'}")

    def run_full_simulation(self):
        """اجرای کامل جام و برگرداندن قهرمان."""
        # ریست آمار تیم‌ها
        for team in self.teams:
            team.reset_stats()

        self.seed_and_draw_groups()
        self.run_group_stage()
        self.setup_knockout_bracket()
        self.run_knockout_stage()
        return self.champion

    def most_likely_champion(self, num_simulations=1000):
        """شبیه‌سازی تعداد مشخصی بار و محاسبه درصد قهرمانی."""
        if num_simulations <= 0:
            raise ValueError("Number of simulations must be positive!")

        counts = defaultdict(int)
        print(f"\nRunning {num_simulations} simulations...")

        for i in range(num_simulations):
            for team in self.teams:
                team.reset_stats()
            self.seed_and_draw_groups()
            self.run_group_stage()
            self.setup_knockout_bracket()
            self.run_knockout_stage()
            if self.champion:
                counts[self.champion.name] += 1

            if (i + 1) % 100 == 0:
                print(f"  Progress: {i + 1}/{num_simulations}")

        print(f"\n--- Results of {num_simulations} simulations ---")
        print(f"{'Rank':<6}{'Team':<20}{'Wins':<12}{'Percent':<10}")
        print("-" * 50)
        for i, (name, count) in enumerate(sorted(counts.items(), key=lambda x: -x[1]), 1):
            print(f"{i:<6}{name:<20}{count:<12}{(count/num_simulations)*100:<10.2f}%")

    def display_bracket(self):
        """براکت حذفی آخرین شبیه‌سازی رو نمایش می‌ده."""
        if not self.last_bracket:
            print("No simulation has been run yet!")
            return
        print("\n--- Knockout Bracket ---")
        for round_name, stage in self.last_bracket.items():
            print(f"\n{round_name}:")
            for match in stage.matches:
                print(f"  {match.team1.name} vs {match.team2.name} -> {match.goals1}-{match.goals2}")