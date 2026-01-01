import random

questions = [
    ("who invented zero", "aryabhatta"),
    ("father of maths", "archimedes"),
    ("atomic number of oxygen", "8"),
    ("capital of uttarakhand", "dehradun"),
    ("value of sin90", "1"),
    ("who conceived first digital computer", "charles babbage")
]

def run_quiz():
    score = 0
    qs = random.sample(questions, 4)
    for q, ans in qs:
        u = input(q + "? ").strip().lower()
        if u == ans:
            score += 1
        else:
            print("wrong, ans is", ans)
    print(f"final score: {score}/4")
