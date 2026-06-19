import requests

class TheMovieDb:
    def __init__(self, api_key):
        self.api_url = "https://api.themoviedb.org/3"
        self.api_key = api_key

    def getPopulars(self):
        try:
            response = requests.get(
                f"{self.api_url}/movie/popular",
                params={
                    "api_key": self.api_key,
                    "language": "en-US",
                    "page": 1
                },
                timeout=10
            )
            response.raise_for_status()
            return response.json()

        except requests.exceptions.RequestException as e:
            print("Popular Movies Error:", e)
            return {"results": []}

    def getSearchResults(self, keyword):
        try:
            response = requests.get(
                f"{self.api_url}/search/movie",
                params={
                    "api_key": self.api_key,
                    "query": keyword,
                    "language": "en-US",
                    "page": 1
                },
                timeout=10
            )
            response.raise_for_status()
            return response.json()

        except requests.exceptions.RequestException as e:
            print("Search Movies Error:", e)
            return {"results": []}