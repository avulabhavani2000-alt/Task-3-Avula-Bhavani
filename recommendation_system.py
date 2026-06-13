print("=" * 60)
print("       AI MOVIE RECOMMENDATION SYSTEM")
print("=" * 60)

movies = {
    "action": [
        "Avengers: Endgame",
        "John Wick",
        "Mission Impossible",
        "Mad Max: Fury Road",
        "The Dark Knight"
    ],
    "comedy": [
        "3 Idiots",
        "Jumanji",
        "Home Alone",
        "The Mask",
        "Free Guy"
    ],
    "science fiction": [
        "Interstellar",
        "Inception",
        "Avatar",
        "The Martian",
        "Blade Runner 2049"
    ],
    "romance": [
        "Titanic",
        "The Notebook",
        "La La Land",
        "Me Before You",
        "A Walk to Remember"
    ],
    "horror": [
        "The Conjuring",
        "Insidious",
        "IT",
        "Annabelle",
        "The Nun"
    ]
}

while True:

    print("\nAvailable Genres:")
    for genre in movies:
        print("•", genre.title())

    choice = input(
        "\nEnter your favorite genre (or 'exit'): "
    ).lower()

    if choice == "exit":
        print("\nThank you for using the AI Recommendation System!")
        break

    elif choice in movies:

        print("\nRecommended Movies:")
        print("-" * 40)

        for i, movie in enumerate(movies[choice], start=1):
            print(f"{i}. {movie}")

        rating = int(
            input(
                "\nRate this genre from 1 to 5: "
            )
        )

        if rating >= 4:
            print("Great! You really like this genre.")
        elif rating == 3:
            print("Good choice! You seem interested in this genre.")
        else:
            print("You may want to explore other genres too.")

        print("\nAdditional Recommendation:")
        if choice == "action":
            print("Recommended Genre: Science Fiction")
        elif choice == "science fiction":
            print("Recommended Genre: Action")
        elif choice == "comedy":
            print("Recommended Genre: Romance")
        elif choice == "romance":
            print("Recommended Genre: Comedy")
        elif choice == "horror":
            print("Recommended Genre: Thriller")

    else:
        print("\nSorry! Genre not available.")
        print("Try: Action, Comedy, Romance, Horror, Science Fiction")