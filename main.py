import os
from dotenv import load_dotenv
from movie_api import TheMovieDb

load_dotenv()

api_key = os.getenv("TMDB_API_KEY")
movieApi = TheMovieDb(api_key)

while True:
    choice = input("\n1- Popular Movies\n2- Search Movies\n3- Exit\nChoice: ")

    if choice == "3":
        break

    elif choice == "1":
        movies = movieApi.getPopulars()

        for movie in movies.get("results", []):
            print(movie.get("title"))

    elif choice == "2":
        keyword = input("movie name: ")
        movies = movieApi.getSearchResults(keyword)

        results = movies.get("results", [])

        if not results:
            print("No movies found.")

        else:
            best = results[0]

            print("\nBEST MATCH")
            print("------------------------------")
            print(f"Title: {best.get('title')}")
            print(f"Rating: {best.get('vote_average')}")
            print(f"Release Date: {best.get('release_date')}")
            print("------------------------------")

            top10 = sorted(
                results,
                key=lambda x: x.get("vote_average", 0),
                reverse=True
            )[:10]

            print("\nTOP RESULTS (BY RATING)")

            for movie in top10:
                print("\n------------------------------")
                print(f"Title: {movie.get('title')}")
                print(f"Rating: {movie.get('vote_average')}")
                print(f"Release Date: {movie.get('release_date')}")
                print("------------------------------")

    else:
        print("Invalid choice. Please try again.")