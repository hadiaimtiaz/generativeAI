# trip_service.py

from datetime import date
from typing import Optional

from database import (
    get_user_by_username,
    insert_trip,
    update_user_xp_and_level,
    get_total_eco_km_for_user,
    add_achievement,
    get_achievements,
)
from gamification_service import calculate_points, calculate_level, get_new_badges


# These are the only allowed modes
VALID_MODES = ["walk", "bike", "bus", "train", "car"]


def log_trip_for_user(
    username: str,
    mode: str,
    distance_km: float,
    trip_date: Optional[str] = None,
) -> str:
    """
    Log a trip, update XP, level, and achievements.
    Returns a human-readable summary string.
    """

    # 1) Find user
    user = get_user_by_username(username)
    if user is None:
        return "User does not exist."

    # 2) Validate mode
    mode = mode.lower().strip()
    if mode not in VALID_MODES:
        return f"Invalid mode. Valid modes: {', '.join(VALID_MODES)}"

    # 3) Validate distance
    if distance_km <= 0:
        return "Distance must be positive."

    # 4) Default date to today
    if trip_date is None:
        trip_date = date.today().isoformat()

    # 5) Calculate points
    points = calculate_points(mode, distance_km)

    # 6) Insert trip record
    insert_trip(user["id"], trip_date, mode, distance_km, points)

    # 7) Update user XP and level
    new_total_xp = user["total_xp"] + points
    new_level = calculate_level(new_total_xp)
    update_user_xp_and_level(user["id"], new_total_xp, new_level)

    # 8) Calculate eco km + new badges
    total_eco_km = get_total_eco_km_for_user(user["id"])
    potential_badges = get_new_badges(new_total_xp, total_eco_km)
    already_have = set(get_achievements(user["id"]))
    newly_unlocked = [b for b in potential_badges if b not in already_have]
    for badge in newly_unlocked:
        add_achievement(user["id"], badge)

    # 9) Build summary text
    summary = (
        f"Trip logged for {username}: {distance_km} km by {mode}, "
        f"+{points} XP (Total XP: {new_total_xp}, Level: {new_level})."
    )
    if newly_unlocked:
        summary += f" New badges: {', '.join(newly_unlocked)}"
    return summary
