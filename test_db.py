#!/usr/bin/env python3
"""
Test script to check local database
"""

import local_db

# Initialize sample data
local_db.initialize_sample_data()

print("🎬 Testing Local Database")
print("=" * 50)

# Test movies
movies = local_db.get_all_movies()
print(f"📽️ Movies found: {len(movies)}")
for movie in movies:
    print(f"  - {movie['title']} (ID: {movie['movie_id']})")
    
    # Test showtimes for this movie
    showtimes = local_db.get_showtimes_by_movie(movie['movie_id'])
    print(f"    Showtimes: {len(showtimes)}")
    for showtime in showtimes[:2]:  # Show first 2
        print(f"      - {showtime['show_date']} at {showtime['show_time']} (ID: {showtime['showtime_id']})")

print("\n🎫 Testing booking flow...")

# Test a booking
if movies and len(movies) > 0:
    movie = movies[0]
    showtimes = local_db.get_showtimes_by_movie(movie['movie_id'])
    if showtimes:
        showtime = showtimes[0]
        print(f"✅ Movie: {movie['title']}")
        print(f"✅ Showtime: {showtime['show_date']} at {showtime['show_time']}")
        print(f"✅ Movie ID: {movie['movie_id']}")
        print(f"✅ Showtime ID: {showtime['showtime_id']}")
        
        # Test occupied seats
        occupied = local_db.get_occupied_seats(showtime['showtime_id'])
        print(f"✅ Occupied seats: {occupied}")
    else:
        print("❌ No showtimes found for movie")
else:
    print("❌ No movies found")

print("\n🔍 Database contents:")
print(f"Movies: {len(local_db.DATABASE['movies'])}")
print(f"Showtimes: {len(local_db.DATABASE['showtimes'])}")
print(f"Users: {len(local_db.DATABASE['users'])}")
print(f"Bookings: {len(local_db.DATABASE['bookings'])}")
