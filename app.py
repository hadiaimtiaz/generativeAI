from database import (
    init_db,
    create_user,
    get_user_by_username,
)
from trip_service import log_trip_for_user
from stats_service import get_user_stats, get_leaderboard


def print_menu():
    print("\n=== TransTrack Quest ===")
    print("1. Register new user")
    print("2. Log in as user")
    print("3. Log a trip")
    print("4. View my stats")
    print("5. View leaderboard")
    print("6. Exit")


def main():
    init_db()
    current_username = None

    while True:
        print_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            username = input("Choose a username: ").strip()
            if not username:
                print("Username cannot be empty.")
                continue
            if get_user_by_username(username) is not None:
                print("Username already exists.")
                continue
            try:
                create_user(username)
                print(f"User '{username}' created successfully.")
            except Exception as e:
                print("Error creating user:", e)

        elif choice == "2":
            username = input("Enter username: ").strip()
            user = get_user_by_username(username)
            if user is None:
                print("User not found. Please register first.")
            else:
                current_username = username
                print(f"Logged in as {current_username}.")

        elif choice == "3":
            if current_username is None:
                print("You must log in first.")
                continue
            mode = input("Enter mode (walk/bike/bus/train/car): ").strip()
            try:
                distance = float(input("Enter distance in km: ").strip())
            except ValueError:
                print("Invalid distance.")
                continue

            result = log_trip_for_user(current_username, mode, distance)
            print(result)

        elif choice == "4":
            if current_username is None:
                print("You must log in first.")
                continue
            stats = get_user_stats(current_username, get_user_by_username)
            if stats is None:
                print("User not found.")
                continue
            print(f"\n--- Stats for {stats['username']} ---")
            print(f"Total XP: {stats['total_xp']}")
            print(f"Level: {stats['level']}")
            print(f"Total distance: {stats['total_distance']:.2f} km")
            print(f"Total trips: {stats['total_trips']}")
            if stats["achievements"]:
                print("Badges:", ", ".join(stats["achievements"]))
            else:
                print("No badges yet.")

        elif choice == "5":
            leaderboard = get_leaderboard()
            print("\n--- Leaderboard (by XP) ---")
            print("Rank | Username        | XP   | Level")
            print("----------------------------------------")
            for idx, user in enumerate(leaderboard, start=1):
                print(
                    f"{idx:>4} | {user['username']:<14} | "
                    f"{user['total_xp']:<4} | {user['level']}"
                )

        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
