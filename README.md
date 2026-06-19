# 🎬 Movie Search App (TMDB API)

A Python-based command-line application that interacts with The Movie Database (TMDB) API to fetch, search, and display movie information.

---

## 📌 Features
- Fetch popular movies
- Search movies by keyword
- Show best match result
- Show top 10 movies sorted by rating
- Error handling with try/except
- Secure API key usage with `.env`

---

## 🧠 What I Learned
- REST API usage (TMDB)
- JSON data handling in Python
- Modular code structure
- Error handling (try/except, raise_for_status)
- Sorting data with lambda functions
- Using environment variables securely

---

## Project Structure
movie-app/
│
├── main.py
├── movie_api.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md

---

## Installation & Setup

### Clone the repository
git clone https://github.com/your-username/movie-app.git
cd movie-app

### Install dependencies
pip install -r requirements.txt

### Create .env file
TMDB_API_KEY=your_api_key_here

---

## 🚀 Run the Project
python main.py

---

## 🎮 Usage
1- Popular Movies  
2- Search Movies  
3- Exit  

Example:
Choice: 2  
movie name: The Dark Knight  

---

## 📊 Output Example

BEST MATCH  
Title: The Dark Knight  
Rating: 9.0  
Release Date: 2008-07-16  

TOP RESULTS  
- The Dark Knight  
- The Dark Knight Rises  
- Batman Begins  

---

## ⚠️ Notes
- Requires TMDB API key
- Internet connection required
- API rate limits may apply

---

## 🚀 Future Improvements
- Movie details page by ID
- Poster image support
- Pagination system
- Advanced filtering (year, genre, rating)
- Caching API responses

---

## 👨‍💻 Author
Python project built for learning API integration and software design fundamentals