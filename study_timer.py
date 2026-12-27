"""A beginner-friendly command-line study timer."""

import time


def get_minutes(prompt):
    """Ask for a positive whole number of minutes."""
    while True:
        answer = input(prompt).strip()
        try:
            minutes = int(answer)
            if minutes > 0:
                return minutes
        except ValueError:
            pass
        print("Please enter a whole number greater than 0.")


def countdown(minutes, label):
    """Count down one minute at a time, showing progress in the terminal."""
    total_seconds = minutes * 60
    for remaining in range(total_seconds, 0, -1):
        mins, seconds = divmod(remaining, 60)
        print(f"\r{label}: {mins:02d}:{seconds:02d}", end="", flush=True)
        time.sleep(1)
    print(f"\r{label}: 00:00")
    print("Time is up!\a")


def main():
    print("Study Break Timer")
    print("Press Ctrl+C if you need to stop early.\n")
    study_minutes = get_minutes("How many minutes should you study? ")
    break_minutes = get_minutes("How many minutes should your break be? ")

    print("\nStarting your study session...")
    countdown(study_minutes, "Study")
    print(f"Take a break for {break_minutes} minute(s).")
    countdown(break_minutes, "Break")
    print("Great job completing a study session!")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nTimer stopped. See you next time!")
