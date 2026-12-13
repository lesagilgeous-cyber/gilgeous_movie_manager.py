# Author: Lesa Gilgeous
# Date: 12/13/2026
# Description: Movie Collection Manager. Stores movies as dictionaries in a list,
#   displays them, sorts them, finds the top rated, and averages the ratings.
# Tier attempted: Base
#
# TEST RESULTS (fill in after running the tests)

def create_movie(title, year, genres, rating):
    """Build and return a movie dictionary."""
    return {"title": title, "year": year, "genres": genres, "rating": rating}


def display_movies(movies, heading):
    """Print a formatted table of movies under a heading."""
    print(f"\n{heading}")
    print("-" * 70)
    if len(movies) == 0:
        print("No movies in this collection.")
        return
    for movie in movies:
        genre_text = " / ".join(movie["genres"])
        print(f"{movie['title']:<30}{movie['year']:<8}{genre_text:<24}{movie['rating']:>4}")


def find_top_rated(movies, n):
    """Return the top n movies by rating without changing the original list."""
    ranked = sorted(movies, key=lambda movie: movie["rating"], reverse=True)
    return ranked[:n]


def get_average_rating(movies):
    """Return the average rating rounded to two decimals (0.0 if empty)."""
    if len(movies) == 0:
        return 0.0
    total = 0.0
    for movie in movies:
        total += movie["rating"]
    return round(total / len(movies), 2)

# Starter collection of five movies
movies = [
    {"title": "Inception", "year": 2010, "genres": ["Sci-Fi", "Thriller"], "rating": 8.8},
    {"title": "The Shawshank Redemption", "year": 1994, "genres": ["Drama"], "rating": 9.3},
    {"title": "The Godfather", "year": 1972, "genres": ["Crime", "Drama"], "rating": 9.2},
    {"title": "The Dark Knight", "year": 2008, "genres": ["Action", "Crime"], "rating": 9.0},
    {"title": "Forrest Gump", "year": 1994, "genres": ["Drama", "Romance"], "rating": 8.8},
]

display_movies(movies, "Your Movie Collection")

# Ask the user to add two new movies
for number in range(1, 3):
    print(f"\n--- New Movie {number} ---")
    title = input("Title: ").strip()
    year = int(input("Year: "))
    genre_text = input("Genres (separated by commas): ")
    genres = [genre.strip() for genre in genre_text.split(",")]
    rating = float(input("Rating (0-10): "))
    movies.append(create_movie(title, year, genres, rating))

# Sort in place by year, then display
movies.sort(key=lambda movie: movie["year"])
display_movies(movies, "All Movies Sorted by Year")

# Top 3 rated
display_movies(find_top_rated(movies, 3), "Top 3 Rated Movies")

# Average rating
print(f"\nCollection average rating: {get_average_rating(movies)}")