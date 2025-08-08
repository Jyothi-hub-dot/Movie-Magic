#!/usr/bin/env python3
"""
Debug movie images and check what's happening
"""

import local_db
import requests

def test_image_urls():
    """Test if movie image URLs are accessible"""
    print("🖼️ Testing Movie Image URLs")
    print("=" * 50)
    
    # Get movies from database
    movies = local_db.get_all_movies()
    
    if not movies:
        print("❌ No movies found in database")
        return
    
    print(f"📽️ Found {len(movies)} movies in database")
    
    for i, movie in enumerate(movies[:3]):  # Test first 3 movies
        print(f"\n🎬 Movie {i+1}: {movie.get('title', 'Unknown')}")
        
        # Check poster URL
        poster_url = movie.get('poster_path')
        if poster_url:
            print(f"   Poster URL: {poster_url}")
            try:
                response = requests.head(poster_url, timeout=5)
                if response.status_code == 200:
                    print(f"   ✅ Poster accessible (Status: {response.status_code})")
                else:
                    print(f"   ❌ Poster not accessible (Status: {response.status_code})")
            except Exception as e:
                print(f"   ❌ Poster error: {e}")
        else:
            print("   ⚠️ No poster URL found")
        
        # Check backdrop URL
        backdrop_url = movie.get('backdrop_path')
        if backdrop_url:
            print(f"   Backdrop URL: {backdrop_url}")
            try:
                response = requests.head(backdrop_url, timeout=5)
                if response.status_code == 200:
                    print(f"   ✅ Backdrop accessible (Status: {response.status_code})")
                else:
                    print(f"   ❌ Backdrop not accessible (Status: {response.status_code})")
            except Exception as e:
                print(f"   ❌ Backdrop error: {e}")
        else:
            print("   ⚠️ No backdrop URL found")

def check_movie_data_structure():
    """Check the structure of movie data"""
    print("\n📊 Movie Data Structure")
    print("=" * 50)
    
    movies = local_db.get_all_movies()
    
    if movies:
        movie = movies[0]
        print(f"Sample movie keys: {list(movie.keys())}")
        print(f"Sample movie data:")
        for key, value in movie.items():
            if isinstance(value, str) and len(value) > 100:
                print(f"  {key}: {value[:100]}...")
            else:
                print(f"  {key}: {value}")
    else:
        print("❌ No movies found")

def test_static_files():
    """Test if static CSS file is accessible"""
    print("\n🎨 Testing Static Files")
    print("=" * 50)
    
    import os
    css_file = "static/css/movie-images.css"
    
    if os.path.exists(css_file):
        print(f"✅ CSS file exists: {css_file}")
        with open(css_file, 'r') as f:
            content = f.read()
            print(f"   File size: {len(content)} characters")
    else:
        print(f"❌ CSS file not found: {css_file}")

if __name__ == "__main__":
    print("🔍 Debugging Movie Images")
    print("=" * 50)
    
    # Initialize database
    local_db.initialize_sample_data()
    
    # Run tests
    check_movie_data_structure()
    test_image_urls()
    test_static_files()
    
    print("\n🎯 Debug complete!")
