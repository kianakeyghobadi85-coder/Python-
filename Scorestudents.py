students = {
    "zahra": {
        "Python": 18,
        "html": 16,
        "c++": 20
    },
    "kiana": {
        "Python": 20,
        "html": 19,
        "c++": 18
    },
    "sahra": {
        "Python": 15,
        "html": 17,
        "c++": 16
    }
}
for name, grades in students.items():
    total = 0
    count = 0
    for subject, score in grades.items():
        total += score
        count += 1
    average = total / count
    print(name, "Average:", average)