#!/usr/bin/env python3
"""
Real Movie API Service for MovieMagic
Fetches current movies, ratings, posters, and details from TMDB API
"""

import requests
import os
from datetime import datetime, timedelta
from dotenv import load_dotenv
import json

load_dotenv()

# TMDB API Configuration
TMDB_API_KEY = os.environ.get('TMDB_API_KEY', 'demo_key')
TMDB_BASE_URL = 'https://api.themoviedb.org/3'
TMDB_IMAGE_BASE_URL = 'https://image.tmdb.org/t/p/w500'
TMDB_BACKDROP_BASE_URL = 'https://image.tmdb.org/t/p/w1280'

def get_tmdb_headers():
    """Get headers for TMDB API requests"""
    return {
        'Authorization': f'Bearer {TMDB_API_KEY}',
        'Content-Type': 'application/json'
    }

def fetch_now_playing_movies():
    """Fetch currently playing movies from TMDB"""
    try:
        url = f"{TMDB_BASE_URL}/movie/now_playing"
        params = {
            'api_key': TMDB_API_KEY,
            'language': 'en-US',
            'page': 1,
            'region': 'IN'  # India region
        }
        
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        
        data = response.json()
        movies = []
        
        for movie_data in data.get('results', [])[:20]:  # Get top 20 movies
            movie = format_movie_data(movie_data)
            movies.append(movie)
        
        print(f"✅ Fetched {len(movies)} now playing movies from TMDB")
        return movies
        
    except Exception as e:
        print(f"❌ Error fetching now playing movies: {e}")
        return get_fallback_movies()

def fetch_popular_movies():
    """Fetch popular movies from TMDB"""
    try:
        url = f"{TMDB_BASE_URL}/movie/popular"
        params = {
            'api_key': TMDB_API_KEY,
            'language': 'en-US',
            'page': 1,
            'region': 'IN'
        }
        
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        
        data = response.json()
        movies = []
        
        for movie_data in data.get('results', [])[:15]:  # Get top 15 popular movies
            movie = format_movie_data(movie_data)
            movies.append(movie)
        
        print(f"✅ Fetched {len(movies)} popular movies from TMDB")
        return movies
        
    except Exception as e:
        print(f"❌ Error fetching popular movies: {e}")
        return []

def fetch_upcoming_movies():
    """Fetch upcoming movies from TMDB"""
    try:
        url = f"{TMDB_BASE_URL}/movie/upcoming"
        params = {
            'api_key': TMDB_API_KEY,
            'language': 'en-US',
            'page': 1,
            'region': 'IN'
        }
        
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        
        data = response.json()
        movies = []
        
        for movie_data in data.get('results', [])[:10]:  # Get top 10 upcoming movies
            movie = format_movie_data(movie_data)
            movies.append(movie)
        
        print(f"✅ Fetched {len(movies)} upcoming movies from TMDB")
        return movies
        
    except Exception as e:
        print(f"❌ Error fetching upcoming movies: {e}")
        return []

def fetch_movie_details(tmdb_id):
    """Fetch detailed information for a specific movie"""
    try:
        url = f"{TMDB_BASE_URL}/movie/{tmdb_id}"
        params = {
            'api_key': TMDB_API_KEY,
            'language': 'en-US',
            'append_to_response': 'credits,videos,reviews'
        }
        
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        
        movie_data = response.json()
        return format_detailed_movie_data(movie_data)
        
    except Exception as e:
        print(f"❌ Error fetching movie details for ID {tmdb_id}: {e}")
        return None

def format_movie_data(movie_data):
    """Format TMDB movie data for our database"""
    return {
        'tmdb_id': movie_data.get('id'),
        'title': movie_data.get('title', 'Unknown Title'),
        'original_title': movie_data.get('original_title'),
        'overview': movie_data.get('overview', 'No description available'),
        'release_date': movie_data.get('release_date', ''),
        'poster_path': f"{TMDB_IMAGE_BASE_URL}{movie_data.get('poster_path')}" if movie_data.get('poster_path') else None,
        'backdrop_path': f"{TMDB_BACKDROP_BASE_URL}{movie_data.get('backdrop_path')}" if movie_data.get('backdrop_path') else None,
        'vote_average': movie_data.get('vote_average', 0),
        'vote_count': movie_data.get('vote_count', 0),
        'popularity': movie_data.get('popularity', 0),
        'adult': movie_data.get('adult', False),
        'genre_ids': movie_data.get('genre_ids', []),
        'original_language': movie_data.get('original_language', 'en'),
        'is_active': True,
        'source': 'tmdb'
    }

def format_detailed_movie_data(movie_data):
    """Format detailed TMDB movie data"""
    # Get director from credits
    director = 'Unknown'
    if 'credits' in movie_data and 'crew' in movie_data['credits']:
        for crew_member in movie_data['credits']['crew']:
            if crew_member.get('job') == 'Director':
                director = crew_member.get('name', 'Unknown')
                break
    
    # Get main cast
    cast = []
    if 'credits' in movie_data and 'cast' in movie_data['credits']:
        cast = [actor.get('name') for actor in movie_data['credits']['cast'][:5]]
    
    # Get trailer
    trailer_url = None
    if 'videos' in movie_data and 'results' in movie_data['videos']:
        for video in movie_data['videos']['results']:
            if video.get('type') == 'Trailer' and video.get('site') == 'YouTube':
                trailer_url = f"https://www.youtube.com/watch?v={video.get('key')}"
                break
    
    # Get genres
    genres = [genre.get('name') for genre in movie_data.get('genres', [])]
    
    return {
        'tmdb_id': movie_data.get('id'),
        'title': movie_data.get('title'),
        'original_title': movie_data.get('original_title'),
        'overview': movie_data.get('overview'),
        'release_date': movie_data.get('release_date'),
        'runtime': movie_data.get('runtime', 120),
        'director': director,
        'cast': cast,
        'genres': genres,
        'genre': genres[0] if genres else 'Drama',  # For compatibility
        'poster_path': f"{TMDB_IMAGE_BASE_URL}{movie_data.get('poster_path')}" if movie_data.get('poster_path') else None,
        'backdrop_path': f"{TMDB_BACKDROP_BASE_URL}{movie_data.get('backdrop_path')}" if movie_data.get('backdrop_path') else None,
        'trailer_url': trailer_url,
        'vote_average': movie_data.get('vote_average', 0),
        'vote_count': movie_data.get('vote_count', 0),
        'popularity': movie_data.get('popularity', 0),
        'budget': movie_data.get('budget', 0),
        'revenue': movie_data.get('revenue', 0),
        'rating': get_rating_from_vote_average(movie_data.get('vote_average', 0)),
        'language': movie_data.get('original_language', 'en'),
        'is_active': True,
        'source': 'tmdb'
    }

def get_rating_from_vote_average(vote_average):
    """Convert TMDB vote average to rating category"""
    if vote_average >= 8.0:
        return 'A'
    elif vote_average >= 7.0:
        return 'U/A'
    elif vote_average >= 6.0:
        return 'U'
    else:
        return 'PG-13'

def search_movies(query):
    """Search movies by title"""
    try:
        url = f"{TMDB_BASE_URL}/search/movie"
        params = {
            'api_key': TMDB_API_KEY,
            'language': 'en-US',
            'query': query,
            'page': 1,
            'include_adult': False,
            'region': 'IN'
        }
        
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        
        data = response.json()
        movies = []
        
        for movie_data in data.get('results', [])[:10]:  # Get top 10 search results
            movie = format_movie_data(movie_data)
            movies.append(movie)
        
        print(f"✅ Found {len(movies)} movies for query: {query}")
        return movies
        
    except Exception as e:
        print(f"❌ Error searching movies: {e}")
        return []

def get_fallback_movies():
    """Fallback movies when API is not available"""
    return [
        {
            'title': 'Avengers: Endgame',
            'director': 'Anthony Russo, Joe Russo',
            'genre': 'action',
            'release_date': '2019-04-26',
            'overview': 'The epic conclusion to the Infinity Saga.',
            'runtime': 181,
            'rating': 'PG-13',
            'vote_average': 8.4,
            'language': 'English',
            'is_active': True,
            'source': 'fallback'
        },
        {
            'title': 'Spider-Man: No Way Home',
            'director': 'Jon Watts',
            'genre': 'action',
            'release_date': '2021-12-17',
            'overview': 'Spider-Man faces his greatest challenge yet.',
            'runtime': 148,
            'rating': 'PG-13',
            'vote_average': 8.2,
            'language': 'English',
            'is_active': True,
            'source': 'fallback'
        },
        {
            'title': 'The Batman',
            'director': 'Matt Reeves',
            'genre': 'action',
            'release_date': '2022-03-04',
            'overview': 'Batman ventures into Gotham City\'s underworld.',
            'runtime': 176,
            'rating': 'PG-13',
            'vote_average': 7.8,
            'language': 'English',
            'is_active': True,
            'source': 'fallback'
        }
    ]

def test_tmdb_connection():
    """Test TMDB API connection"""
    try:
        url = f"{TMDB_BASE_URL}/configuration"
        params = {'api_key': TMDB_API_KEY}
        
        response = requests.get(url, params=params, timeout=5)
        response.raise_for_status()
        
        print("✅ TMDB API connection successful!")
        return True
        
    except Exception as e:
        print(f"❌ TMDB API connection failed: {e}")
        print("💡 Using fallback movie data")
        return False

if __name__ == "__main__":
    # Test the API service
    print("🎬 Testing Movie API Service...")
    print("=" * 50)
    
    # Test connection
    if test_tmdb_connection():
        # Test fetching movies
        movies = fetch_now_playing_movies()
        if movies:
            print(f"\n📽️ Sample movie: {movies[0]['title']}")
            print(f"   Rating: {movies[0].get('vote_average', 'N/A')}")
            print(f"   Overview: {movies[0].get('overview', 'N/A')[:100]}...")
    
    print("\n🎯 Movie API Service ready!")
