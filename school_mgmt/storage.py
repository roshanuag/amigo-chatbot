import os

FILE_NAME = "students_db.txt"

def save_record(roll, name, cls, marks):
    with open(FILE_NAME, "a") as f:
        f.write(f"{roll},{name},{cls},{marks}\n")

def load_all():
    if not os.path.exists(FILE_NAME):
        return []
    rows = []
    with open(FILE_NAME, "r") as f:
        for line in f:
            parts = line.strip().split(",")
            if len(parts) == 4:
                rows.append(parts)
    return rows

def search_by_roll(roll):
    for row in load_all():
        if row[0] == str(roll):
            return row
    return None
