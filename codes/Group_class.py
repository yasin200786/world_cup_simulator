"""
World Cup 2026 Simulator - Group 
Student Name: yasin ashari
Student ID: 404130343
"""

import random
from Match_class import Match


# کلاس Group - مدیریت یک گروه ۴ تیمی در مرحله گروهی
# این کلاس تمام مسابقات دور‌های گروه را اجرا کرده،
# رتبه‌بندی تیم‌ها را بر اساس قوانین فیفا (امتیاز، تفاضل، گل زده)
# محاسبه و دو تیم اول گروه را برای صعود به مرحله حذفی مشخص می‌کند.
class Group:
    """این کلاس یه گروه از تیم‌ها رو نمایش می‌ده. هر گروه 4 تیم داره و به صورت دوره‌ای بازی می‌کنن."""

    def __init__(self, name, teams):
        self.name = name
        self.teams = teams
        for team in teams:
            team.group = name

    def play_all_matches(self):
        """تمام مسابقات گروه رو انجام می‌ده. هر تیم با سه تیم دیگر یه بار بازی می‌کنه."""
        for i in range(len(self.teams)):
            for j in range(i + 1, len(self.teams)):
                match = Match(self.teams[i], self.teams[j], is_knockout=False)
                match.play()
                print(f"  Group {self.name}: {match}")

    def get_ranking(self):
        """
        تیم‌های گروه رو بر اساس امتیاز، تفاضل گل و گل زده مرتب می‌کنه.
        در صورت تساوی کامل، ترتیب به‌صورت تصادفی تعیین می‌شود.
        """
        sorted_teams = sorted(self.teams, key=lambda t: (-t.points, -t.goal_difference(), -t.goals_for))
        
        # شکستن تساوی تصادفی برای تیم‌هایی که در هر سه معیار برابرند
        i = 0
        while i < len(sorted_teams):
            j = i
            while j < len(sorted_teams) - 1 and (
                sorted_teams[j].points == sorted_teams[j+1].points and
                sorted_teams[j].goal_difference() == sorted_teams[j+1].goal_difference() and
                sorted_teams[j].goals_for == sorted_teams[j+1].goals_for
            ):
                j += 1
            if j > i:
                # shuffle the sublist from i to j (inclusive)
                sub = sorted_teams[i:j+1]
                random.shuffle(sub)
                sorted_teams[i:j+1] = sub
            i = j + 1
        
        return sorted_teams

    def advance_teams(self):
        """برگرداندن دو تیم اول گروه (first_team, second_team)"""
        ranking = self.get_ranking()
        return ranking[0], ranking[1]

    def print_standings(self):
        """جدول رده‌بندی گروه رو چاپ می‌کنه."""
        print(f"\n--- Group {self.name} Standings ---")
        print(f"{'Rank':<6}{'Team':<15}{'P':<4}{'W':<4}{'D':<4}{'L':<4}{'GF':<4}{'GA':<4}{'GD':<4}{'Pts':<4}")
        print("-" * 55)
        for i, team in enumerate(self.get_ranking(), 1):
            gd = team.goal_difference()
            played = team.wins + team.draws + team.losses
            print(f"{i:<6}{team.name:<15}{played:<4}{team.wins:<4}{team.draws:<4}{team.losses:<4}"
                  f"{team.goals_for:<4}{team.goals_against:<4}{gd:<4}{team.points:<4}")
        return self.get_ranking()