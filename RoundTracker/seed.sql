PRAGMA foreign_keys = ON;

INSERT INTO users (id, name) VALUES (1, 'Indy');

INSERT INTO courses (id, name) VALUES (1, 'Surrey Golf Course');

INSERT INTO holes (course_id, hole_number, par) VALUES
    (1, 1, 4), (1, 2, 3), (1, 3, 5),
    (1, 4, 4), (1, 5, 4), (1, 6, 3),
    (1, 7, 4), (1, 8, 5), (1, 9, 4);

INSERT INTO rounds (id, user_id, course_id, played_on) VALUES 
    (1, 1, 1, '2026-12-29');

INSERT INTO scores (round_id, hole_number, strokes) VALUES
    (1, 1, 5), (1, 2, 3), (1, 3, 6),
    (1, 4, 4), (1, 5, 5), (1, 6, 4),
    (1, 7, 4), (1, 8, 6), (1, 9, 5);