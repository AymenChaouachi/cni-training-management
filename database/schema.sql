-- Training types (templates: what the training is)
CREATE TABLE IF NOT EXISTS training_types (
    id       INTEGER PRIMARY KEY AUTOINCREMENT,
    title    TEXT UNIQUE NOT NULL,
    duration INTEGER NOT NULL
);

-- Training sessions (when and where it happens)
CREATE TABLE IF NOT EXISTS trainings (
    id               INTEGER PRIMARY KEY AUTOINCREMENT,
    training_type_id INTEGER NOT NULL,
    start_date       TEXT NOT NULL,
    end_date         TEXT NOT NULL,
    location         TEXT NOT NULL,
    trainers         TEXT NOT NULL,
    FOREIGN KEY (training_type_id) REFERENCES training_types(id)
);

-- Participants
CREATE TABLE IF NOT EXISTS participants (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    first_name_fr TEXT NOT NULL,
    last_name_fr  TEXT NOT NULL,
    first_name_ar TEXT NOT NULL,
    last_name_ar  TEXT NOT NULL,
    cin           TEXT UNIQUE NOT NULL,
    email         TEXT NOT NULL,
    phone         TEXT,
    enterprise    TEXT NOT NULL,
    service       TEXT
);

-- Attendance per day
-- UNIQUE constraint prevents duplicate entries at the database level
CREATE TABLE IF NOT EXISTS attendance (
    id             INTEGER PRIMARY KEY AUTOINCREMENT,
    participant_id INTEGER NOT NULL,
    training_id    INTEGER NOT NULL,
    date           TEXT NOT NULL,
    present        INTEGER DEFAULT 0,
    UNIQUE(participant_id, training_id, date),
    FOREIGN KEY(participant_id) REFERENCES participants(id),
    FOREIGN KEY(training_id)    REFERENCES trainings(id)
);

-- Satisfaction surveys (anonymous, no participant_id)
CREATE TABLE IF NOT EXISTS satisfaction (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    training_id  INTEGER NOT NULL,
    environment  INTEGER,
    trainer      INTEGER,
    objectives   INTEGER,
    services     INTEGER,
    suggestion   TEXT,
    FOREIGN KEY(training_id) REFERENCES trainings(id)
);