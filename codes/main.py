"""
World Cup 2026 Simulator - Main 
Student Name: yasin ashari
Student ID: 404130343
"""

from worldcup_simulator import WorldCupSimulator

# تابع main - اجرای منوی اصلی برنامه
# این تابع یک حلقه‌ی بی‌نهایت ایجاد کرده و با دریافت ورودی کاربر،
# عملیات مربوط به هر گزینه (بارگذاری، قرعه‌کشی، شبیه‌سازی و ...)
# را اجرا می‌کند.
def main():
    sim = WorldCupSimulator()

    while True:
        print("\n" + "=" * 60)
        print("WORLD CUP 2026 SIMULATOR")
        print("=" * 60)
        print("1) Load teams from CSV file")
        print("2) Draw groups (auto seeding)")
        print("3) Run group stage and show tables")
        print("4) Run full tournament (group + knockout)")
        print("5) Run multiple simulations and show champion percentages")
        print("6) Show knockout bracket of last simulation")
        print("7) Exit")

        choice = input("Your choice: ").strip()

        if choice == "1":
            filename = input("CSV file name (default: worldcup_2026_teams.csv): ").strip()
            if not filename:
                filename = "worldcup_2026_teams.csv"
            try:
                sim.load_teams_from_csv(filename)
            except Exception as e:
                print(f"Error: {e}")

        elif choice == "2":
            if not sim.teams:
                print(" Please load teams first!")
                continue
            try:
                sim.seed_and_draw_groups()
            except Exception as e:
                print(f"Error: {e}")

        elif choice == "3":
            if not sim.groups:
                print(" Please do group draw first!")
                continue
            try:
                sim.run_group_stage()
            except Exception as e:
                print(f"Error: {e}")

        elif choice == "4":
            if not sim.teams:
                print(" Please load teams first!")
                continue
            try:
                sim.run_full_simulation()
            except Exception as e:
                print(f"Error: {e}")

        elif choice == "5":
            if not sim.teams:
                print(" Please load teams first!")
                continue
            try:
                num = input("Number of simulations (default 1000): ").strip()
                num = int(num) if num else 1000
                sim.most_likely_champion(num)
            except ValueError as e:
                print(f"Error: {e}")

        elif choice == "6":
            sim.display_bracket()

        elif choice == "7":
            print("Goodbye!")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()