#!/usr/bin/env python3
"""
Simple local database for MovieMagic testing
Uses Python dictionaries to simulate database operations
"""

import uuid
from datetime import datetime
import json
import os

# In-memory database
DATABASE = {
    'users': {},
    'movies': {},
    'showtimes': {},
    'bookings': {},
    'reviews': {},
    'feedback': {}
}

# File to persist data
DB_FILE = 'moviemagic_local_db.json'

def load_database():
    """Load database from file if it exists"""
    global DATABASE
    if os.path.exists(DB_FILE):
        try:
            with open(DB_FILE, 'r') as f:
                DATABASE = json.load(f)
        except:
            pass

def save_database():
    """Save database to file"""
    try:
        with open(DB_FILE, 'w') as f:
            json.dump(DATABASE, f, indent=2)
    except:
        pass

def create_user(user_data):
    """Create a new user"""
    user_id = str(uuid.uuid4())
    user_data['user_id'] = user_id
    user_data['created_at'] = datetime.now().isoformat()
    DATABASE['users'][user_data['email']] = user_data
    save_database()
    return user_data

def get_user_by_email(email):
    """Get user by email"""
    return DATABASE['users'].get(email)

def get_user_by_id(user_id):
    """Get user by user_id"""
    for user in DATABASE['users'].values():
        if user.get('user_id') == user_id:
            return user
    return None

def create_movie(movie_data):
    """Create a new movie"""
    movie_id = str(uuid.uuid4())
    movie_data['movie_id'] = movie_id
    movie_data['created_at'] = datetime.now().isoformat()
    DATABASE['movies'][movie_id] = movie_data
    save_database()
    return movie_data

def get_all_movies():
    """Get all movies"""
    return list(DATABASE['movies'].values())

def get_movie_by_id(movie_id):
    """Get movie by ID"""
    return DATABASE['movies'].get(movie_id)

def search_movies(query=None, genre=None):
    """Search movies by title or genre"""
    movies = list(DATABASE['movies'].values())
    
    if query:
        movies = [m for m in movies if query.lower() in m.get('title', '').lower()]
    
    if genre:
        movies = [m for m in movies if m.get('genre', '').lower() == genre.lower()]
    
    return movies

def create_showtime(showtime_data):
    """Create a new showtime"""
    showtime_id = str(uuid.uuid4())
    showtime_data['showtime_id'] = showtime_id
    showtime_data['created_at'] = datetime.now().isoformat()
    DATABASE['showtimes'][showtime_id] = showtime_data
    save_database()
    return showtime_data

def get_showtimes_by_movie(movie_id):
    """Get showtimes for a movie"""
    return [s for s in DATABASE['showtimes'].values() if s.get('movie_id') == movie_id]

def get_showtime_by_id(showtime_id):
    """Get showtime by ID"""
    return DATABASE['showtimes'].get(showtime_id)

def create_booking(booking_data):
    """Create a new booking"""
    booking_id = str(uuid.uuid4())
    booking_data['booking_id'] = booking_id
    booking_data['created_at'] = datetime.now().isoformat()

    # Set default status if not provided
    if 'booking_status' not in booking_data:
        booking_data['booking_status'] = 'confirmed'

    # Ensure seats is a list for compatibility
    if 'selected_seats' in booking_data and 'seats' not in booking_data:
        booking_data['seats'] = [seat['id'] for seat in booking_data['selected_seats']]

    DATABASE['bookings'][booking_id] = booking_data
    save_database()
    return booking_data

def get_bookings_by_user(user_id):
    """Get bookings for a user"""
    return [b for b in DATABASE['bookings'].values() if b.get('user_id') == user_id]

def get_booking_by_id(booking_id):
    """Get booking by ID"""
    return DATABASE['bookings'].get(booking_id)

def get_occupied_seats(showtime_id):
    """Get occupied seats for a showtime"""
    occupied = []
    for booking in DATABASE['bookings'].values():
        if booking.get('showtime_id') == showtime_id:
            occupied.extend(booking.get('seats', []))
    return occupied

def create_review(review_data):
    """Create a new review"""
    review_id = str(uuid.uuid4())
    review_data['review_id'] = review_id
    review_data['created_at'] = datetime.now().isoformat()
    DATABASE['reviews'][review_id] = review_data
    save_database()
    return review_data

def get_reviews_by_movie(movie_id):
    """Get reviews for a movie"""
    return [r for r in DATABASE['reviews'].values() if r.get('movie_id') == movie_id]

def create_feedback(feedback_data):
    """Create new feedback"""
    feedback_id = str(uuid.uuid4())
    feedback_data['feedback_id'] = feedback_id
    if 'created_at' not in feedback_data:
        feedback_data['created_at'] = datetime.now().isoformat()
    DATABASE['feedback'][feedback_id] = feedback_data
    save_database()
    return feedback_data

def get_all_feedback():
    """Get all feedback"""
    return list(DATABASE['feedback'].values())

def get_feedback_by_user(user_id):
    """Get feedback by user"""
    return [f for f in DATABASE['feedback'].values() if f.get('user_id') == user_id]

def refresh_movie_data():
    """Refresh movie data from API"""
    try:
        import movie_api_service

        print("🔄 Refreshing movie data from TMDB API...")

        # Fetch latest movies
        now_playing = movie_api_service.fetch_now_playing_movies()
        popular = movie_api_service.fetch_popular_movies()
        upcoming = movie_api_service.fetch_upcoming_movies()

        # Combine all movies and remove duplicates
        all_movies = {}
        for movie_list in [now_playing, popular, upcoming]:
            for movie in movie_list:
                if movie.get('tmdb_id'):
                    all_movies[movie['tmdb_id']] = movie

        # Clear existing movies and add new ones
        DATABASE['movies'].clear()
        DATABASE['showtimes'].clear()

        movies_added = 0
        for movie_data in all_movies.values():
            if movies_added < 30:  # Limit to 30 movies
                create_movie(movie_data)
                movies_added += 1

        # Regenerate showtimes
        generate_showtimes_for_all_movies()

        print(f"✅ Refreshed {movies_added} movies from TMDB")
        return True

    except Exception as e:
        print(f"❌ Error refreshing movie data: {e}")
        return False

def search_real_movies(query):
    """Search for real movies using API"""
    try:
        import movie_api_service

        print(f"🔍 Searching for movies: {query}")
        results = movie_api_service.search_movies(query)

        # Add to database if not exists
        for movie_data in results:
            if movie_data.get('tmdb_id'):
                existing = None
                for movie in DATABASE['movies'].values():
                    if movie.get('tmdb_id') == movie_data['tmdb_id']:
                        existing = movie
                        break

                if not existing:
                    new_movie = create_movie(movie_data)
                    generate_showtimes_for_movie(new_movie)

        return results

    except Exception as e:
        print(f"❌ Error searching real movies: {e}")
        return []

def generate_showtimes_for_movie(movie):
    """Generate showtimes for a specific movie"""
    from datetime import datetime, timedelta
    import random

    show_times = ['10:00', '13:30', '16:45', '20:00', '22:30']
    theaters = [
        {'name': 'MovieMagic IMAX', 'screen': 'IMAX Screen', 'premium': True},
        {'name': 'MovieMagic Dolby Atmos', 'screen': 'Screen 1', 'premium': True},
        {'name': 'MovieMagic Cinema Hall', 'screen': 'Screen 2', 'premium': False},
        {'name': 'MovieMagic Multiplex', 'screen': 'Screen 3', 'premium': False}
    ]

    for i in range(7):  # Next 7 days
        show_date = (datetime.now() + timedelta(days=i)).strftime('%Y-%m-%d')

        for theater in theaters:
            times = show_times[:3] if theater['premium'] else show_times

            for show_time in times:
                if random.random() < 0.8:  # 80% chance
                    showtime_data = {
                        'movie_id': movie['movie_id'],
                        'show_date': show_date,
                        'show_time': show_time,
                        'theater_name': theater['name'],
                        'screen_number': theater['screen'],
                        'total_seats': 120 if theater['premium'] else 80,
                        'available_seats': random.randint(20, 120 if theater['premium'] else 80),
                        'ticket_price': 200.0 if theater['premium'] else 150.0,
                        'is_active': True
                    }
                    create_showtime(showtime_data)

def generate_showtimes_for_all_movies():
    """Generate showtimes for all movies in database"""
    for movie in DATABASE['movies'].values():
        generate_showtimes_for_movie(movie)

def initialize_sample_data():
    """Initialize with sample data or fetch from API"""
    print("🎬 Initializing movie data...")

    # Always refresh with enhanced movie data that includes images
    DATABASE['movies'].clear()
    DATABASE['showtimes'].clear()

    # Try to fetch real movies from API
    try:
        import movie_api_service

        print("📡 Fetching real movies from TMDB API...")
        real_movies = movie_api_service.fetch_now_playing_movies()

        if real_movies and len(real_movies) > 0:
            print(f"✅ Loaded {len(real_movies)} real movies from TMDB")
            movies = real_movies
        else:
            print("⚠️ No real movies fetched, using enhanced fallback data")
            movies = get_fallback_movies()
    except Exception as e:
        print(f"❌ Error fetching real movies: {e}")
        print("💡 Using enhanced fallback movie data with images")
        movies = get_fallback_movies()

def get_fallback_movies():
    """Fallback movies when API is not available"""
    return [
        {
            'title': 'Avengers: Endgame',
            'genre': 'action',
            'director': 'Anthony Russo, Joe Russo',
            'release_date': '2019-04-26',
            'overview': 'The epic conclusion to the Infinity Saga that brings together all Marvel heroes for the ultimate battle against Thanos.',
            'runtime': 181,
            'rating': 'PG-13',
            'language': 'English',
            'vote_average': 8.4,
            'poster_path': 'https://image.tmdb.org/t/p/w500/or06FN3Dka5tukK1e9sl16pB3iy.jpg',
            'backdrop_path': 'https://image.tmdb.org/t/p/w1280/7RyHsO4yDXtBv1zUU3mTpHeQ0d5.jpg',
            'trailer_url': 'https://www.youtube.com/watch?v=TcMBFSGVi1c',
            'is_active': True,
            'source': 'fallback'
        },
        {
            'title': 'Spider-Man: No Way Home',
            'genre': 'action',
            'director': 'Jon Watts',
            'release_date': '2021-12-17',
            'overview': 'Spider-Man faces his greatest challenge yet when his identity is revealed and he must team up with previous Spider-Man incarnations.',
            'runtime': 148,
            'rating': 'PG-13',
            'language': 'English',
            'vote_average': 8.2,
            'poster_path': 'https://image.tmdb.org/t/p/w500/1g0dhYtq4irTY1GPXvft6k4YLjm.jpg',
            'backdrop_path': 'https://image.tmdb.org/t/p/w1280/14QbnygCuTO0vl7CAFmPf1fgZfV.jpg',
            'trailer_url': 'https://www.youtube.com/watch?v=JfVOs4VSpmA',
            'is_active': True,
            'source': 'fallback'
        },
        {
            'title': 'The Batman',
            'genre': 'action',
            'director': 'Matt Reeves',
            'release_date': '2022-03-04',
            'overview': 'Batman ventures into Gotham City\'s underworld when a sadistic killer leaves behind a trail of cryptic clues.',
            'runtime': 176,
            'rating': 'PG-13',
            'language': 'English',
            'vote_average': 7.8,
            'poster_path': 'https://image.tmdb.org/t/p/w500/b0PlSFdDwbyK0cf5RxwDpaOJQvQ.jpg',
            'backdrop_path': 'https://image.tmdb.org/t/p/w1280/qqHQsStV6exghCM7zbObuYBiYxw.jpg',
            'trailer_url': 'https://www.youtube.com/watch?v=mqqft2x_Aa4',
            'is_active': True,
            'source': 'fallback'
        },
        {
            'title': 'Top Gun: Maverick',
            'genre': 'action',
            'director': 'Joseph Kosinski',
            'release_date': '2022-05-27',
            'overview': 'After thirty years, Maverick is still pushing the envelope as a top naval aviator, training a new generation of pilots.',
            'runtime': 130,
            'rating': 'PG-13',
            'language': 'English',
            'vote_average': 8.3,
            'poster_path': 'https://image.tmdb.org/t/p/w500/62HCnUTziyWcpDaBO2i1DX17ljH.jpg',
            'backdrop_path': 'https://image.tmdb.org/t/p/w1280/odJ4hx6g6vBt4lBWKFD1tI8WS4x.jpg',
            'trailer_url': 'https://www.youtube.com/watch?v=qSqVVswa420',
            'is_active': True,
            'source': 'fallback'
        },
        {
            'title': 'Black Panther: Wakanda Forever',
            'genre': 'action',
            'director': 'Ryan Coogler',
            'release_date': '2022-11-11',
            'overview': 'The people of Wakanda fight to protect their home from intervening world powers as they mourn the death of King T\'Challa.',
            'runtime': 161,
            'rating': 'PG-13',
            'language': 'English',
            'vote_average': 7.3,
            'poster_path': 'https://image.tmdb.org/t/p/w500/sv1xJUazXeYqALzczSZ3O6nkH75.jpg',
            'backdrop_path': 'https://image.tmdb.org/t/p/w1280/yYrvN5WFeGYjJnRzhY0QXuo4Isw.jpg',
            'trailer_url': 'https://www.youtube.com/watch?v=_Z3QKkl1WyM',
            'is_active': True,
            'source': 'fallback'
        },
        {
            'title': 'Avatar: The Way of Water',
            'genre': 'sci-fi',
            'director': 'James Cameron',
            'release_date': '2022-12-16',
            'overview': 'Jake Sully lives with his newfound family formed on the extrasolar moon Pandora.',
            'runtime': 192,
            'rating': 'PG-13',
            'language': 'English',
            'vote_average': 7.6,
            'poster_path': 'https://image.tmdb.org/t/p/w500/t6HIqrRAclMCA60NsSmeqe9RmNV.jpg',
            'backdrop_path': 'https://image.tmdb.org/t/p/w1280/s16H6tpK2utvwDtzZ8Qy4qm5Emw.jpg',
            'trailer_url': 'https://www.youtube.com/watch?v=d9MyW72ELq0',
            'is_active': True,
            'source': 'fallback'
        }
    ]

    # Create movies and showtimes
    from datetime import datetime, timedelta
    show_times = ['10:00', '13:30', '16:45', '20:00', '22:30']
    theaters = [
        {'name': 'MovieMagic IMAX', 'screen': 'IMAX Screen', 'premium': True},
        {'name': 'MovieMagic Dolby Atmos', 'screen': 'Screen 1', 'premium': True},
        {'name': 'MovieMagic Cinema Hall', 'screen': 'Screen 2', 'premium': False},
        {'name': 'MovieMagic Multiplex', 'screen': 'Screen 3', 'premium': False}
    ]

    for movie_data in movies:
        movie = create_movie(movie_data)

        # Create showtimes for next 7 days
        for i in range(7):
            show_date = (datetime.now() + timedelta(days=i)).strftime('%Y-%m-%d')

            # Different theaters have different showtimes
            for theater in theaters:
                # Premium theaters have fewer shows
                times = show_times[:3] if theater['premium'] else show_times

                for show_time in times:
                    # Skip some showtimes randomly for realism
                    import random
                    if random.random() < 0.8:  # 80% chance of having this showtime
                        showtime_data = {
                            'movie_id': movie['movie_id'],
                            'show_date': show_date,
                            'show_time': show_time,
                            'theater_name': theater['name'],
                            'screen_number': theater['screen'],
                            'total_seats': 120 if theater['premium'] else 80,
                            'available_seats': random.randint(20, 120 if theater['premium'] else 80),
                            'ticket_price': 200.0 if theater['premium'] else 150.0,
                            'is_active': True
                        }
                        create_showtime(showtime_data)

# Load database on import
load_database()
