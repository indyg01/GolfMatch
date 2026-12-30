CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);

CREATE TABLE courses (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);

CREATE TABLE holes (
    course_id INTEGER NOT NULL REFERENCES courses(id),
    hole_number INTEGER NOT NULL,
    par INTEGER NOT NULL,
    PRIMARY KEY (course_id, hole_number)
);

CREATE TABLE rounds (
    id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(id),
    course_id INTEGER NOT NULL REFERENCES courses(id),
    played_on TEXT NOT NULL
);

CREATE TABLE scores (
    round_id INTEGER NOT NULL REFERENCES rounds(id),
    hole_number INTEGER NOT NULL,
    strokes INTEGER NOT NULL,
    PRIMARY KEY (round_id, hole_number)
);