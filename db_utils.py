"""
db_utils.py
------------
Database helper functions for the AI Product Planning Tool.

This module is responsible for:
1. Creating the SQLite database and table (if they don't exist).
2. Calculating a "Priority Score" for each feature request.
3. Adding, reading, updating, and deleting features.

Priority Score Algorithm
-------------------------
We combine three signals recruiters/PMs care about:

    - Customer Votes        -> how much demand exists (capped at 100 votes = full score)
    - Business Impact (1-10) -> how much this feature helps the business
    - Engineering Effort (1-10) -> how expensive it is to build (LOWER is better)

Formula:
    priority_score = (votes_score * 0.3) + (impact_score * 0.4) + (effort_score * 0.3)

Where each component is normalized to a 0-100 scale:
    votes_score  = min(customer_votes, 100)
    impact_score = business_impact * 10
    effort_score = (10 - engineering_effort) * 10   # inverted: low effort = high score

Final priority_score is rounded to the nearest whole number (0-100).
"""

import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "features.db")
SCHEMA_PATH = os.path.join(os.path.dirname(__file__), "..", "sql", "schema.sql")


def get_connection():
    """Create (if needed) and return a connection to the SQLite database."""
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Initialize the database using the schema.sql file."""
    conn = get_connection()
    with open(SCHEMA_PATH, "r") as f:
        conn.executescript(f.read())
    conn.commit()
    conn.close()


def calculate_priority_score(customer_votes: int, business_impact: int, engineering_effort: int) -> float:
    """
    Calculate a 0-100 priority score.

    Args:
        customer_votes: number of customer votes/requests (int, >= 0)
        business_impact: 1 (low) to 10 (high)
        engineering_effort: 1 (low effort) to 10 (high effort)

    Returns:
        Rounded priority score (0-100)
    """
    votes_score = min(customer_votes, 100)
    impact_score = business_impact * 10
    effort_score = (10 - engineering_effort) * 10

    score = (votes_score * 0.3) + (impact_score * 0.4) + (effort_score * 0.3)
    return round(score, 1)


def add_feature(name, description, customer_votes, business_impact, engineering_effort):
    """Insert a new feature into the database, calculating its priority score."""
    score = calculate_priority_score(customer_votes, business_impact, engineering_effort)
    conn = get_connection()
    conn.execute(
        """INSERT INTO features
           (name, description, customer_votes, business_impact, engineering_effort, priority_score)
           VALUES (?, ?, ?, ?, ?, ?)""",
        (name, description, customer_votes, business_impact, engineering_effort, score),
    )
    conn.commit()
    conn.close()
    return score


def get_all_features():
    """Return all features, ordered by priority score (highest first)."""
    conn = get_connection()
    rows = conn.execute("SELECT * FROM features ORDER BY priority_score DESC").fetchall()
    conn.close()
    return [dict(row) for row in rows]


def delete_feature(feature_id):
    """Delete a feature by its id."""
    conn = get_connection()
    conn.execute("DELETE FROM features WHERE id = ?", (feature_id,))
    conn.commit()
    conn.close()


def get_stats():
    """Return dashboard stats: total features, high priority count, average score."""
    features = get_all_features()
    total = len(features)
    high_priority = len([f for f in features if f["priority_score"] >= 70])
    avg_score = round(sum(f["priority_score"] for f in features) / total, 1) if total else 0
    return {
        "total": total,
        "high_priority": high_priority,
        "avg_score": avg_score,
    }
