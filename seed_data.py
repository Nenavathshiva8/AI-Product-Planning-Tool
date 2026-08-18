"""
seed_data.py
-------------
Run this once to create the database and load a few sample features,
so the dashboard isn't empty the first time you open it.

Usage:
    python seed_data.py
"""

from db_utils import init_db, add_feature, get_all_features

SAMPLE_FEATURES = [
    ("Dark Mode", "Add a dark theme option across the app.", 45, 6, 3),
    ("Voice Payment", "Allow users to pay using voice commands.", 30, 7, 6),
    ("QR Improvement", "Improve QR scanning speed and accuracy.", 80, 9, 2),
]

if __name__ == "__main__":
    init_db()

    if len(get_all_features()) == 0:
        for name, desc, votes, impact, effort in SAMPLE_FEATURES:
            score = add_feature(name, desc, votes, impact, effort)
            print(f"Added '{name}' with priority score {score}")
    else:
        print("Database already has data. Skipping seed.")
