# models.py
from dataclasses import dataclass
from typing import List


@dataclass
class Trip:
    id: int
    user_id: int
    date: str
    mode: str
    distance_km: float
    points_awarded: int


@dataclass
class UserStats:
    username: str
    total_xp: int
    level: int
    total_distance: float
    total_trips: int
    achievements: List[str]



