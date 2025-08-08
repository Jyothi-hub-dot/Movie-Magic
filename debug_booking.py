#!/usr/bin/env python3
"""
Debug booking form issues
"""

import local_db

# Initialize sample data
local_db.initialize_sample_data()

print("🔍 Debugging Booking Form Issues")
print("=" * 50)

# Test database
movies = local_db.get_all_movies()
print(f"📽️ Movies in database: {len(movies)}")

if movies:
    movie = movies[0]
    print(f"✅ Sample movie: {movie['title']}")
    print(f"   Movie ID: {movie['movie_id']}")
    
    # Test showtimes
    showtimes = local_db.get_showtimes_by_movie(movie['movie_id'])
    print(f"🕐 Showtimes for movie: {len(showtimes)}")
    
    if showtimes:
        showtime = showtimes[0]
        print(f"✅ Sample showtime: {showtime['show_date']} at {showtime['show_time']}")
        print(f"   Showtime ID: {showtime['showtime_id']}")
        
        # Test occupied seats
        occupied = local_db.get_occupied_seats(showtime['showtime_id'])
        print(f"💺 Occupied seats: {occupied}")
        
        # Test booking URL
        booking_url = f"/booking/{movie['movie_id']}/{showtime['showtime_id']}"
        print(f"🔗 Booking URL: {booking_url}")
        
        print("\n✅ Database is working correctly!")
        print("The issue might be with:")
        print("1. Flask app not running properly")
        print("2. Template rendering error")
        print("3. Session/authentication issue")
        
    else:
        print("❌ No showtimes found")
else:
    print("❌ No movies found")

# Test template rendering
print("\n🧪 Testing template rendering...")
try:
    from flask import Flask, render_template
    
    app = Flask(__name__)
    
    with app.app_context():
        # Test if template exists
        try:
            # Try to render the template with sample data
            movie = movies[0] if movies else {}
            showtime = showtimes[0] if showtimes else {}
            occupied_seats = []
            
            html = render_template('booking_form.html', 
                                 movie=movie, 
                                 showtime=showtime, 
                                 occupied_seats=occupied_seats)
            print("✅ Template renders successfully!")
            print(f"   Template length: {len(html)} characters")
            
        except Exception as e:
            print(f"❌ Template rendering error: {e}")
            print("   Check booking_form.html for syntax errors")
            
except Exception as e:
    print(f"❌ Flask import error: {e}")

print("\n🔧 Troubleshooting Steps:")
print("1. Make sure you're logged in before accessing booking form")
print("2. Check browser console for JavaScript errors")
print("3. Verify Flask app is running with debug output")
print("4. Try accessing /home first, then click 'Book Now'")
