import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("transtrack.db")


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    cur = conn.cursor()

    # Users table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            total_xp INTEGER NOT NULL DEFAULT 0,
            level INTEGER NOT NULL DEFAULT 1
        );
    """)

    # Trips table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS trips (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            date TEXT NOT NULL,
            mode TEXT NOT NULL,
            distance_km REAL NOT NULL,
            points_awarded INTEGER NOT NULL,
            FOREIGN KEY(user_id) REFERENCES users(id)
        );
    """)

    # Achievements table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS achievements (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            badge_name TEXT NOT NULL,
            UNIQUE(user_id, badge_name),
            FOREIGN KEY(user_id) REFERENCES users(id)
        );
    """)

    conn.commit()
    conn.close()


# =======================
# USER FUNCTIONS
# =======================

def create_user(username: str):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO users (username, total_xp, level) VALUES (?, 0, 1)",
        (username,),
    )
    conn.commit()
    conn.close()


def get_user_by_username(username: str):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE username = ?", (username,))
    row = cur.fetchone()
    conn.close()
    return row


def update_user_xp_and_level(user_id: int, new_xp: int, new_level: int):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "UPDATE users SET total_xp = ?, level = ? WHERE id = ?",
        (new_xp, new_level, user_id),
    )
    conn.commit()
    conn.close()


# =======================
# TRIP FUNCTIONS
# =======================

def insert_trip(user_id: int, date: str, mode: str, distance_km: float, points: int):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO trips (user_id, date, mode, distance_km, points_awarded)
        VALUES (?, ?, ?, ?, ?)
    """, (user_id, date, mode, distance_km, points))
    conn.commit()
    conn.close()


def get_trips_for_user(user_id: int):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT * FROM trips WHERE user_id = ? ORDER BY date DESC",
        (user_id,),
    )
    rows = cur.fetchall()
    conn.close()
    return rows


def get_total_eco_km_for_user(user_id: int):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT SUM(distance_km) AS total_eco_km
        FROM trips
        WHERE user_id = ?
        AND LOWER(mode) IN ('walk', 'bike', 'bus', 'train');
    """, (user_id,))
    row = cur.fetchone()
    conn.close()
    return row["total_eco_km"] if row["total_eco_km"] is not None else 0.0


# =======================
# ACHIEVEMENT FUNCTIONS
# =======================

def add_achievement(user_id: int, badge_name: str):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT OR IGNORE INTO achievements (user_id, badge_name) VALUES (?, ?)",
        (user_id, badge_name),
    )
    conn.commit()
    conn.close()


def get_achievements(user_id: int):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT badge_name FROM achievements WHERE user_id = ?",
        (user_id,),
    )
    rows = cur.fetchall()
    conn.close()
    return [r["badge_name"] for r in rows]


# =======================
# LEADERBOARD
# =======================

def get_all_users():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT id, username, total_xp, level FROM users ORDER BY total_xp DESC"
    )
    rows = cur.fetchall()
    conn.close()
    return rows
