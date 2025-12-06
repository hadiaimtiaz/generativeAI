from database import get_all_users, get_trips_for_user, get_achievements


def get_user_stats(username: str, get_user_by_username_fn):
    user = get_user_by_username_fn(username)
    if user is None:
        return None

    trips = get_trips_for_user(user["id"])
    achievements = get_achievements(user["id"])

    total_distance = sum(t["distance_km"] for t in trips)
    total_trips = len(trips)

    return {
        "username": user["username"],
        "total_xp": user["total_xp"],
        "level": user["level"],
        "total_distance": total_distance,
        "total_trips": total_trips,
        "achievements": achievements,
    }


def get_leaderboard():
    return get_all_users()
