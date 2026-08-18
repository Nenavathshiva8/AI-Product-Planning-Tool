-- AI Product Planning Tool
-- Database schema

CREATE TABLE IF NOT EXISTS features (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    description TEXT,
    customer_votes INTEGER NOT NULL DEFAULT 0,
    business_impact INTEGER NOT NULL,      -- scale 1-10
    engineering_effort INTEGER NOT NULL,    -- scale 1-10
    priority_score REAL NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
