import json
import os
import random
from datetime import datetime, timedelta

class FitnessTracker:
    def __init__(self, filename="profile.json", quotes_file="quotes.json"):
        self.filename = filename
        self.quotes_file = quotes_file
        self.name = ""
        self.workout_days = []
        self.rest_days = []
        self.workout_time = ""
        self.daily_streak = 0
        self.last_workout_date = ""
        self.workout_history = []
        self.quotes = self.load_quotes()

        print("=== 🏋️ Fitness Tracker Console ===")
        self.login()
        self.check_streak_reset()
        
        if self.quotes:
            print(f"\n✨ Motivation: {random.choice(self.quotes)}")
        
        self.main_menu()
        
        
    def login(self):
        name = input("Enter your name: ").strip()
        data = {}
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r") as f:
                    data = json.load(f)
            except (FileNotFoundError, json.JSONDecodeError):
                data = {}

        if name in data:
            self.__dict__.update(data[name])
            self.name = name
            print(f"Welcome back, {self.name}!")
        else:
            self.name = name
            self.create_profile()

    def save_profile(self):
        data = {}
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r") as f:
                    data = json.load(f)
            except (FileNotFoundError, json.JSONDecodeError):
                print("⚠️ Warning: Existing profile data couldn't be read. Overwriting...")
                data = {}
        
        data[self.name] = {
            "name": self.name,
            "workout_days": self.workout_days,
            "rest_days": self.rest_days,
            "workout_time": self.workout_time,
            "daily_streak": self.daily_streak,
            "last_workout_date": self.last_workout_date,
            "workout_history": self.workout_history
        }
        
        with open(self.filename, "w") as f:
            json.dump(data, f, indent=4)

    def load_quotes(self):
        fallbacks = ["Action is the foundational key to all success.", "Don't stop when you're tired. Stop when you're done."]
        if os.path.exists(self.quotes_file):
            try:
                with open(self.quotes_file, "r") as f:
                    return json.load(f).get("quotes", fallbacks)
            except (FileNotFoundError, json.JSONDecodeError):
                return fallbacks
        return fallbacks

    def check_streak_reset(self):
        """Resets streak if the user missed their last scheduled workout day."""
        if not self.last_workout_date:
            return

        today = datetime.now().date()
        last_date = datetime.strptime(self.last_workout_date, "%Y-%m-%d").date()
        
        delta = (today - last_date).days
        if delta > 1:
            yesterday = (datetime.now() - timedelta(1)).strftime("%A")
            if yesterday in self.workout_days:
                print("⚠️ Streak reset! Consistency is key. Start a new one today!")
                self.daily_streak = 0
                self.save_profile()

    def create_profile(self):
        print("\n=== Create Your Profile ===")
        while True:
            try:
                choice = int(input("How many workout days per week? (recommended 3-6, max 7): "))
                if choice < 3 or choice > 7:
                    print("Invalid choice. Please enter a number between 3 and 7.")
                    continue
                if choice == 3:
                    print("Good 3 days is the standard baseline for consistency.")
                elif choice == 4:
                    print("Nice 4 days gives you balance between effort and recovery.")
                elif choice == 5:
                    print("Great 5 days shows strong commitment and steady progress.")
                elif choice == 6:
                    print("Impressive 6 days is ambitious, just be mindful of recovery!")
                elif choice == 7:
                    print("Wow 7 days means no rest! Be careful, recovery is essential.")
                break
            except ValueError:
                print("Please enter a valid number (3-7).")
        
        days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        
        if choice == 7:
            print("7 days selected! Automatically setting all days as workout days. ⚡")
            self.workout_days = days.copy()
            self.rest_days = []
        else:
            print("\nSelect your workout days (enter numbers separated by space no commas needed) :")
            for i, day in enumerate(days, 1):
                print(f"{i}:{day}")
            
            while True:
                selections = input("Your Choices (Enter the nums spaced): ").split()
                try:
                    selected_indexes = sorted(list(set(int(item) for item in selections)))
                    if len(selected_indexes) != choice:
                        print(f"Please enter exactly {choice} unique numbers.")
                        continue
                    if all(1 <= idx <= 7 for idx in selected_indexes):
                        break
                    else:
                        print("Choose numbers between 1 and 7.")
                except ValueError:
                    print("Enter valid numbers only.")
            
            self.workout_days = [days[idx - 1] for idx in selected_indexes]
            self.rest_days = [day for day in days if day not in self.workout_days]
        
        self.workout_time = input("Enter preferred workout time (e.g., 6 AM):").strip().upper()
        self.daily_streak = 0
        self.weekly_streak = 0
        self.save_profile()
        print("\nProfile created successfully! 💪")

    def log_today(self):
        today_name = datetime.now().strftime("%A")
        today_date = datetime.now().strftime("%Y-%m-%d")

        if today_name not in self.workout_days:
            print(f"Today is {today_name}, which is a rest day! Rest is progress too.")
            return

        if any(w["date"] == today_date for w in self.workout_history):
            print("✅ You've already logged today's workout!")
            return

        print(f"\n--- Logging for {today_name} ---")
        workout = input("Workout name (or type 'Push'/'Pull'/'Legs'): ")
        reps = input("Duration/Sets: ")
        
        self.workout_history.append({
            "date": today_date,
            "day": today_name,
            "workout": workout,
            "reps": reps
        })
        
        self.daily_streak += 1
        self.last_workout_date = today_date
        print(f"🔥 Awesome! {workout} logged. Current streak: {self.daily_streak}")
        self.save_profile()

    def show_stats(self):
        print("\n" + "="*25)
        print(f"STATISTICS FOR {self.name.upper()}")
        print(f"Current Streak: {self.daily_streak} Days")
        print(f"Total Workouts: {len(self.workout_history)}")
        
        current_year, current_week, _ = datetime.now().isocalendar()
        
        completed_this_week = 0
        for w in self.workout_history:
            w_year, w_week, _ = datetime.strptime(w["date"], "%Y-%m-%d").isocalendar()
            if w_year == current_year and w_week == current_week:
                completed_this_week += 1
                        
        goal = len(self.workout_days)
        percent = (completed_this_week / goal) * 100 if goal > 0 else 0
        bar = "█" * int(percent / 10) + "-" * (10 - int(percent / 10))
        
        print(f"Weekly Goal:   |{bar}| {percent:.0f}% ({completed_this_week}/{goal})")
        print("="*25)
        
        if input("\nView history? (y/n): ").lower() == 'y':
            for w in self.workout_history[-5:]: # Show last 5
                print(f"• {w['date']}: {w['workout']} - {w['reps']}")

    def reminder(self):
        current_time = datetime.now().strftime("%I %p").lstrip("0").upper()
        if current_time == self.workout_time:
            print("\n🔔 NOTIFICATION: It's workout time! Get moving!")

    def main_menu(self):
        while True:
            self.reminder()
            print("\n1. 🏋️ Log Workout")
            print("2. 📊 View Stats")
            print("3. ⚙️ Update Schedule")
            print("4. 🚪 Exit")

            choice = input("\nAction: ")

            if choice == "1":
                self.log_today()
            elif choice == "2":
                self.show_stats()
            elif choice == "3":
                self.create_profile()
            elif choice == "4":
                print(f"Keep it up, {self.name}. See you next time!")
                if self.quotes:
                    print(f"✨ Parting Motivation: {random.choice(self.quotes)}")
                break
            else:
                print("Invalid choice.")

if __name__ == "__main__":
    FitnessTracker()