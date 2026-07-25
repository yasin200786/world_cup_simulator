"""
World Cup 2026 Simulator - Match 
Student Name: yasin ashari
Student ID: 404130343
"""

# کلاس Match - نمایش و مدیریت یک مسابقه بین دو تیم
# این کلاس یک مسابقه را اجرا کرده، نتیجه (گل‌ها، برنده، پنالتی)
# را ذخیره و آمار تیم‌ها (گل زده، خورده، امتیاز، برد و ...)
# را پس از پایان مسابقه به‌روزرسانی می‌کند.
class Match:
    """این کلاس یه مسابقه بین دو تیم رو نمایش می‌ده."""

    def __init__(self, team1, team2, is_knockout=False):
        self.team1 = team1
        self.team2 = team2
        self.is_knockout = is_knockout
        self.goals1 = self.goals2 = 0
        self.winner = None
        self.went_to_penalties = False
        self.penalties1 = self.penalties2 = 0

    def play(self):
        """مسابقه رو انجام می‌ده، نتیجه رو محاسبه می‌کنه و آمار تیم‌ها رو به‌روزرسانی می‌کنه."""
        result = self.team1._simulate_match_with_details(self.team2, self.is_knockout)

        self.goals1 = result['goals1']
        self.goals2 = result['goals2']
        self.winner = result['winner']
        self.went_to_penalties = result['went_to_penalties']
        self.penalties1 = result.get('penalties1', 0)
        self.penalties2 = result.get('penalties2', 0)

        # به‌روزرسانی آمار
        self.team1.goals_for += self.goals1
        self.team1.goals_against += self.goals2
        self.team2.goals_for += self.goals2
        self.team2.goals_against += self.goals1

        if self.winner == self.team1:
            self.team1.wins += 1
            self.team2.losses += 1
            if not self.is_knockout:
                self.team1.points += 3
        elif self.winner == self.team2:
            self.team2.wins += 1
            self.team1.losses += 1
            if not self.is_knockout:
                self.team2.points += 3
        else:
            self.team1.draws += 1
            self.team2.draws += 1
            if not self.is_knockout:
                self.team1.points += 1
                self.team2.points += 1

    def __str__(self):
        result = f"{self.team1.name} {self.goals1} - {self.goals2} {self.team2.name}"
        if self.went_to_penalties:
            result += f" (PEN: {self.penalties1}-{self.penalties2})"
        result += f"  => Winner: {self.winner.name if self.winner else 'Draw'}"
        return result