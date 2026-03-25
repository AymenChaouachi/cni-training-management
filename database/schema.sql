-- Participants
CREATE TABLE IF NOT EXISTS participants (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    first_name_fr TEXT NOT NULL,
    last_name_fr TEXT NOT NULL,
    first_name_ar TEXT NOT NULL,
    last_name_ar TEXT NOT NULL,
    cin TEXT UNIQUE NOT NULL,
    email TEXT NOT NULL,
    phone TEXT,
    enterprise TEXT NOT NULL,
    service TEXT
);

-- Trainings
CREATE TABLE IF NOT EXISTS trainings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    start_date TEXT NOT NULL,
    end_date TEXT NOT NULL,
    location TEXT NOT NULL,
    trainers TEXT NOT NULL
);

-- Attendance per day
CREATE TABLE attendance (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    participant_id INTEGER NOT NULL,
    training_id INTEGER NOT NULL,
    date TEXT NOT NULL,
    present INTEGER DEFAULT 0,
    FOREIGN KEY(participant_id) REFERENCES participants(id),
    FOREIGN KEY(training_id) REFERENCES trainings(id)
);



-- Satisfaction
CREATE TABLE IF NOT EXISTS satisfaction (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    training_id INTEGER,
    environment INTEGER,
    trainer INTEGER,
    objectives INTEGER,
    services INTEGER,
    suggestion TEXT
);
