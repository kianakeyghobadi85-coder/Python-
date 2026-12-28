def calculate_average(scores):

    if len(scores) == 0:
        raise ValueError("The grades list is empty!")

    return sum(scores) / len(scores)


try:
    grades = []

    print(calculate_average(grades))

except ValueError as err:
    print(f"Error handled: {err}")
