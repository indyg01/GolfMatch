import sqlite3
from validate import validate_round

def save_round(user_id, course_id, played_on, strokes):
    errors = validate_round(strokes)
    if errors:
        return errors

    conn = sqlite3.connect("golf.db")
    conn.execute("PRAGMA foreign_keys = ON")

    cur = conn.execute(
        "INSERT INTO rounds (user_id, course_id, played_on) VALUES (?, ?, ?)",
        (user_id, course_id, played_on),
    )
    round_id = cur.lastrowid

    for hole, s in enumerate(strokes, start=1):
        conn.execute(
            "INSERT INTO scores (round_id, hole_number, strokes) VALUES (?, ?, ?)",
            (round_id, hole, s),
        )

    conn.commit()
    conn.close()
    return []

def list_rounds(user_id):
    conn = sqlite3.connect("golf.db")
    rows = conn.execute(
        """
        SELECT r.id, r.played_on, c.name,
               SUM(s.strokes) AS strokes,
               SUM(h.par) AS par
        FROM rounds r
        JOIN courses c ON c.id = r.course_id
        JOIN scores s ON s.round_id = r.id
        JOIN holes h ON h.course_id = r.course_id
                    AND h.hole_number = s.hole_number
        WHERE r.user_id = ?
        GROUP BY r.id
        ORDER BY r.played_on DESC, r.id DESC
        """,
        (user_id,),
    ).fetchall()
    conn.close()
    return rows

def list_courses():
    conn = sqlite3.connect("golf.db")
    rows = conn.execute("SELECT id, name FROM courses ORDER BY name").fetchall()
    conn.close()
    return rows

if __name__ == "__main__":
        for row in list_rounds(1):
            print(row)