movies = []

while True:
    print("\n1. Add Movie")
    print("2. Remove Movie")
    print("3. Show Movies")
    print("4. Sort Movies")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Movie name: ")
        year = int(input("Year: "))
        score = float(input("Score: "))

        movie = (name, year, score)
        movies.append(movie)

    elif choice == "2":
        name = input("Movie name to remove: ")

        for movie in movies:
            if movie[0] == name:
                movies.remove(movie)
                break

    elif choice == "3":
        for movie in movies:
            print(movie)

    elif choice == "4":
        movies.sort(key=lambda x: x[0])

        for movie in movies:
            print(movie)

    elif choice == "5":
        break