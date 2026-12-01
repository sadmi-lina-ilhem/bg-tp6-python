students = [
    (1000, "JOHN", "DOE", 14, 5),
    (2000, "BOB", "CARLTON", 7, 1),
    (3000, "RAYANE", "SMITH", 13, 3)
]

# a function that return the students list as a json object with the matricule and the result of average (ADMIS, AJOURNE)
def A(students: list):
    result = []
    for student in students:
        matricule, first_name, last_name, score1, score2 = student
        average = (score1 + score2) / 2
        is_admitted = B(average)
        status = "ADMIS" if is_admitted else "AJOURNE"
        result.append({
            "matricule": matricule,
            "average": average,
            "status": status
        })
    return result

# a function that takes a single float parameter and returns a boolean
def B(average: float):
    return average >= 10


def C(students: list):
    results = A(students)
    for student in results:
        print(f"{student['matricule']}: {student['status']}")
