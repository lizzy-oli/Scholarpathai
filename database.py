"""
ScholarPath AI — SQLite Database Layer
Handles persistent storage for student profiles and tracked scholarship applications.
"""

import os
import sqlite3
from datetime import datetime

def get_db_path():
    """
    Determines database location. Supports Render persistent disk via DATA_DIR
    or custom DATABASE_PATH environment variables.
    """
    if os.environ.get("DATABASE_PATH"):
        return os.environ.get("DATABASE_PATH")
    data_dir = os.environ.get("DATA_DIR")
    if data_dir:
        return os.path.join(data_dir, "scholarpath.db")
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "scholarpath.db")


DB_PATH = get_db_path()


def get_connection():
    db_file = get_db_path()
    parent_dir = os.path.dirname(os.path.abspath(db_file))
    if parent_dir and not os.path.exists(parent_dir):
        os.makedirs(parent_dir, exist_ok=True)
    conn = sqlite3.connect(db_file)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Initializes tables if they do not exist."""
    conn = get_connection()
    cursor = conn.cursor()

    # Profiles table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS profiles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            marks_percentage REAL,
            cgpa REAL,
            course TEXT,
            level TEXT,
            field TEXT,
            state TEXT,
            category TEXT,
            gender TEXT,
            annual_income REAL,
            study_year TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Tracked applications table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            scholarship_id TEXT NOT NULL UNIQUE,
            scholarship_name TEXT NOT NULL,
            provider TEXT,
            award_amount TEXT,
            status TEXT DEFAULT 'Saved',
            notes TEXT,
            applied_date TEXT,
            deadline TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


def get_profile():
    """Retrieves the most recent student profile, or default template."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM profiles ORDER BY updated_at DESC LIMIT 1")
    row = cursor.fetchone()
    conn.close()

    if row:
        return dict(row)

    # Sensible defaults for demonstration
    return {
        "id": None,
        "name": "",
        "email": "",
        "marks_percentage": 82.5,
        "cgpa": 8.25,
        "course": "B.Tech Computer Science & Engineering",
        "level": "Undergraduate",
        "field": "Engineering",
        "state": "Karnataka",
        "category": "General",
        "gender": "Female",
        "annual_income": 350000,
        "study_year": "1st Year",
        "is_default": True
    }


def save_profile(data):
    """Saves or updates the student profile."""
    conn = get_connection()
    cursor = conn.cursor()

    name = data.get("name", "").strip()
    email = data.get("email", "").strip()
    course = data.get("course", "").strip()
    level = data.get("level", "Undergraduate").strip()
    field = data.get("field", "All").strip()
    state = data.get("state", "All").strip()
    category = data.get("category", "General").strip()
    gender = data.get("gender", "Any").strip()
    study_year = data.get("study_year", "1st Year").strip()

    try:
        marks = float(data.get("marks_percentage", 0)) if data.get("marks_percentage") else None
    except (ValueError, TypeError):
        marks = None

    try:
        cgpa = float(data.get("cgpa", 0)) if data.get("cgpa") else None
        if cgpa and not marks:
            marks = round(cgpa * 9.5, 1)  # Standard conversion formula
        elif marks and not cgpa:
            cgpa = round(marks / 9.5, 2)
    except (ValueError, TypeError):
        cgpa = None

    try:
        income = float(data.get("annual_income", 0)) if data.get("annual_income") else None
    except (ValueError, TypeError):
        income = None

    # Check if a profile exists
    cursor.execute("SELECT id FROM profiles ORDER BY updated_at DESC LIMIT 1")
    existing = cursor.fetchone()

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    if existing:
        profile_id = existing["id"]
        cursor.execute("""
            UPDATE profiles SET
                name = ?, email = ?, marks_percentage = ?, cgpa = ?,
                course = ?, level = ?, field = ?, state = ?,
                category = ?, gender = ?, annual_income = ?,
                study_year = ?, updated_at = ?
            WHERE id = ?
        """, (name, email, marks, cgpa, course, level, field, state, category, gender, income, study_year, now, profile_id))
    else:
        cursor.execute("""
            INSERT INTO profiles (
                name, email, marks_percentage, cgpa, course, level, field,
                state, category, gender, annual_income, study_year, created_at, updated_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (name, email, marks, cgpa, course, level, field, state, category, gender, income, study_year, now, now))
        profile_id = cursor.lastrowid

    conn.commit()
    conn.close()
    return profile_id


def get_tracked_applications():
    """Returns all tracked scholarship applications ordered by update time."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM applications ORDER BY updated_at DESC")
    rows = cursor.fetchall()
    conn.close()
    return [dict(r) for r in rows]


def get_saved_scholarship_ids():
    """Returns a set of scholarship_ids currently saved."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT scholarship_id FROM applications")
    rows = cursor.fetchall()
    conn.close()
    return {r["scholarship_id"] for r in rows}


def add_or_update_application(scholarship_data, status="Saved", notes=""):
    """Adds a scholarship to tracker or updates its status."""
    conn = get_connection()
    cursor = conn.cursor()
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    s_id = scholarship_data.get("id")
    s_name = scholarship_data.get("name")
    provider = scholarship_data.get("provider")
    award = scholarship_data.get("award_amount")
    deadline = scholarship_data.get("deadline_label", scholarship_data.get("deadline", ""))

    cursor.execute("""
        INSERT INTO applications (
            scholarship_id, scholarship_name, provider, award_amount,
            status, notes, deadline, created_at, updated_at
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(scholarship_id) DO UPDATE SET
            status = excluded.status,
            notes = CASE WHEN excluded.notes != '' THEN excluded.notes ELSE applications.notes END,
            updated_at = excluded.updated_at
    """, (s_id, s_name, provider, award, status, notes, deadline, now, now))

    conn.commit()
    conn.close()


def update_application_details(app_id, status, notes, applied_date=None):
    """Updates status, notes, and application date for an application record."""
    conn = get_connection()
    cursor = conn.cursor()
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute("""
        UPDATE applications SET
            status = ?, notes = ?, applied_date = ?, updated_at = ?
        WHERE id = ?
    """, (status, notes, applied_date, now, app_id))

    conn.commit()
    conn.close()


def delete_application(app_id):
    """Removes an application from tracker by row ID."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM applications WHERE id = ?", (app_id,))
    conn.commit()
    conn.close()


def remove_by_scholarship_id(scholarship_id):
    """Removes an application from tracker by scholarship ID."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM applications WHERE scholarship_id = ?", (scholarship_id,))
    conn.commit()
    conn.close()


def get_tracker_stats():
    """Returns count of applications by status."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT status, COUNT(*) as count
        FROM applications
        GROUP BY status
    """)
    rows = cursor.fetchall()
    conn.close()

    stats = {
        "total": 0,
        "Saved": 0,
        "Applied": 0,
        "Under Review": 0,
        "Interview / Shortlisted": 0,
        "Awarded": 0,
        "Rejected": 0
    }
    for r in rows:
        st = r["status"]
        cnt = r["count"]
        stats["total"] += cnt
        if st in stats:
            stats[st] = cnt
        else:
            stats[st] = cnt

    return stats
