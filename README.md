# 🏋️‍♂️ Fitness Tracker CLI

> **Fully Offline CLI Tool** for Comprehensive Workout Tracking and Habit Building

A pure Python command-line application that provides daily workout tracking, streak management, and dynamic motivational feedback. **No external dependencies, no database setup, no internet required** - just fast, reliable terminal-based fitness tracking.

## 🚀 Features Overview

- **👤 Profile Management:** Customized weekly workout schedules and rest day allocations.
- **🔥 Smart Streak Tracking:** Automated daily streak calculations with consistency penalties (streak resets if a scheduled day is missed).
- **💪 Workout Logging:** Record specific exercises, sets, and reps with automatic timestamps.
- **📊 Statistics Dashboard:** Visual progress bars, weekly goal tracking, and historical workout data retrieval.
- **🧠 Dynamic Motivation:** Context-aware motivational quotes from fitness legends.
- **⚡ Zero Dependencies:** Built entirely with Python's Standard Library.

## 📦 Installation & Quick Start

Because this tool relies purely on the standard Python library, setup is instant. Run these commands in your terminal to get started:

```bash
# Clone the repository
git clone https://github.com/Vishnu-Shankar06/fitness-tracker-python.git

# Navigate into the project folder
cd fitness-tracker-python

# Run the application
python user.py
```

## 📊 Sample Output

The application features a clean, responsive terminal UI for checking your progress:

```text
=== 🏋️ Fitness Tracker Console ===
Welcome back, Vishnu Shankar!

✨ Motivation: "Discipline equals freedom. - Jocko Willink"

=========================
STATISTICS FOR VISHNU
Current Streak: 4 Days
Total Workouts: 12
Weekly Goal:   |████████--| 80% (4/5)
=========================
```

## 🏗️ System Architecture

The application is built using a modular, file-based architecture to ensure data persistence without the overhead of a traditional database.

### ⚙️ Core Engine (`user.py`)
The central `FitnessTracker` class handles all business logic, including:
- **State Management:** Loads and syncs user data into memory during execution.
- **Time/Date Calculations:** Uses the `datetime` module for ISO calendar week tracking and day-delta calculations to enforce streak rules.
- **I/O Operations:** Safely reads and writes to local JSON files with error handling for corrupted or missing files.

### 💾 Data Persistence (`profile.json`)
User statistics are stored locally in a structured JSON schema. It acts as a lightweight NoSQL document store:

```json
{
    "Vishnu": {
        "workout_days": ["Monday", "Wednesday", "Friday"],
        "rest_days": ["Tuesday", "Thursday", "Saturday", "Sunday"],
        "workout_time": "6 AM",
        "daily_streak": 4,
        "last_workout_date": "2026-03-10",
        "workout_history": [
            {
                "date": "2026-03-10",
                "day": "Tuesday",
                "workout": "Bench Press",
                "reps": "4 sets/80kg"
            }
        ]
    }
}
```

### 🧠 Content Delivery (`quotes.json`)
A decoupled dataset containing a curated list of over 70 high-impact motivational quotes. Separating this from the core logic allows for easy expansion of the quote database without altering the Python script.

## 🎯 Use Cases

- **Developer Fitness:** A quick way for developers to log workouts without leaving the terminal.
- **Habit Formation:** Strict streak-reset logic enforces discipline and consistency.
- **Python Portfolio:** Demonstrates practical implementation of file I/O, control flow, date manipulation, and data structures.

## 🤝 Contributing

If you would like to contribute to this project, follow these steps:

```bash
# Create a feature branch
git checkout -b feature/new-tracker-metric

# Commit your changes
git commit -m "Add new calorie tracking metric"

# Push to the branch
git push origin feature/new-tracker-metric
```
Then, open a Pull Request!

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
