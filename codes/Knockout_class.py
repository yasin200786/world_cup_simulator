"""
World Cup 2026 Simulator - Knockout Stage 
Student Name: yasin ashari
Student ID: 404130343
"""

from Match_class import Match


# کلاس KnockoutStage - مدیریت یک مرحله حذفی
# این کلاس مسابقات یک مرحله (مثل یک‌هشتم، یک‌چهارم، نیمه‌نهایی، فینال)
# را اجرا کرده، برندگان را مشخص و نتایج را نمایش می‌دهد.
class KnockoutStage:
    """این کلاس یه مرحله حذفی رو نمایش می‌ده (یک‌هشتم، یک‌چهارم، نیمه‌نهایی، فینال)."""

    def __init__(self, round_name, matches):
        self.round_name = round_name
        self.matches = matches

    def play_round(self):
        """تمام مسابقات این مرحله رو انجام می‌ده."""
        for match in self.matches:
            match.play()

    def get_winners(self):
        """لیست تیم‌های برنده رو برمی‌گردونه."""
        return [m.winner for m in self.matches if m.winner]

    def display_results(self):
        """نتایج مسابقات این مرحله رو چاپ می‌کنه."""
        print(f"\n--- {self.round_name} ---")
        for match in self.matches:
            print(f"  {match}")