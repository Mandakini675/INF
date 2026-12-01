from models.movie import Movie


movies = []


# Take details of 5 movies
for i in range(5):

    print(f"\nEnter details for Movie {i + 1}")

    movie_id = int(input("Enter Movie Id: "))
    movie_name = input("Enter Movie Name: ")
    genre = input("Enter Genre: ")
    rating = float(input("Enter Rating: "))
    ticket_price = float(input("Enter Ticket Price: "))

    movie = Movie(
        movie_id,
        movie_name,
        genre,
        rating,
        ticket_price
    )

    movies.append(movie)


# Display all movies
print("\nAll Movies:")

for movie in movies:
    movie.display()


# Movies having rating greater than 8
print("\nMovies with rating greater than 8:")

for movie in movies:
    if movie.rating > 8:
        print(movie.movie_name, movie.rating)


# Display all Action movies
print("\nAction Movies:")

for movie in movies:
    if movie.genre.lower() == "action":
        print(movie.movie_name)


# Find highest-rated movie
highest_movie = movies[0]

for movie in movies:
    if movie.rating > highest_movie.rating:
        highest_movie = movie


print("\nHighest Rated Movie:")
print(highest_movie.movie_name, highest_movie.rating)


# Search movie using Movie Id
search_id = int(input("\nSearch Movie Id: "))

found_movie = None

for movie in movies:
    if movie.movie_id == search_id:
        found_movie = movie
        break


if found_movie is not None:
    print("\nMovie Found:")
    found_movie.display()

else:
    print("\nMovie Not Found")


# Calculate average movie rating
total_rating = 0

for movie in movies:
    total_rating += movie.rating

average_rating = total_rating / len(movies)

print("\nAverage Movie Rating:")
print(f"{average_rating:.2f}")


# Movies whose ticket price is greater than 300
print("\nMovies with ticket price greater than 300:")

for movie in movies:
    if movie.ticket_price > 300:
        print(movie.movie_name, movie.ticket_price)