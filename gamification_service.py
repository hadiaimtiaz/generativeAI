from typing import List

POINTS_PER_KM = {
    "walk": 10,
    "bike": 8,
    "bus": 5,
    "train": 5,
    "car": 1,
}

LEVEL_THRESHOLDS = [0, 100, 250, 500, 1000]


def calculate_points(mode: str, distance_km: float) -> int:
    if distance_km < 0:
        raise ValueError("Distance cannot be negative")
    base = POINTS_PER_KM.get(mode.lower(), 1)
    return int(base * distance_km)


def calculate_level(total_xp: int) -> int:
    level = 1
    for idx, threshold in enumerate(LEVEL_THRESHOLDS, start=1):
        if total_xp >= threshold:
            level = idx
    return level


def eco_mode(mode: str) -> bool:
    return mode.lower() in {"walk", "bike", "bus", "train"}


def get_new_badges(total_xp: int, total_eco_km: float) -> List[str]:
    badges = []
    if total_xp >= 50:
        badges.append("First Steps")
    if total_xp >= 200:
        badges.append("Eco Hero")
    if total_eco_km >= 20:
        badges.append("Walker Lv1")
    if total_eco_km >= 100:
        badges.append("Walker Lv2")
    return badges
