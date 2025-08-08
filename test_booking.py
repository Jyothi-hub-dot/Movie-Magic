#!/usr/bin/env python3
"""
Test booking functionality directly
"""

import requests
import local_db

# Initialize sample data
local_db.initialize_sample_data()

# Get sample data
movies = local_db.get_all_movies()
if movies:
    movie = movies[0]
    showtimes = local_db.get_showtimes_by_movie(movie['movie_id'])
    if showtimes:
        showtime = showtimes[0]
        
        print("🎬 Testing Booking URL")
        print("=" * 50)
        print(f"Movie: {movie['title']}")
        print(f"Movie ID: {movie['movie_id']}")
        print(f"Showtime: {showtime['show_date']} at {showtime['show_time']}")
        print(f"Showtime ID: {showtime['showtime_id']}")
        
        # Test URL
        booking_url = f"http://localhost:5000/booking/{movie['movie_id']}/{showtime['showtime_id']}"
        print(f"\n🔗 Booking URL: {booking_url}")
        
        try:
            # Test if server is responding
            response = requests.get("http://localhost:5000/", timeout=5)
            print(f"✅ Server is responding: {response.status_code}")
            
            # Test booking URL (will redirect to login if not authenticated)
            response = requests.get(booking_url, timeout=5, allow_redirects=False)
            print(f"✅ Booking URL response: {response.status_code}")
            if response.status_code == 302:
                print("   → Redirected (probably to login page)")
            
        except requests.exceptions.RequestException as e:
            print(f"❌ Error testing URL: {e}")
    else:
        print("❌ No showtimes found")
else:
    print("❌ No movies found")
