#!/usr/bin/env python3
"""
Force load enhanced movie data with images
"""

import local_db

def force_load_enhanced_movies():
    """Force load enhanced movies with images"""
    print("🎬 Force Loading Enhanced Movies with Images")
    print("=" * 60)
    
    # Clear existing data
    local_db.DATABASE['movies'].clear()
    local_db.DATABASE['showtimes'].clear()
    
    # Get enhanced fallback movies
    enhanced_movies = local_db.get_fallback_movies()
    
    print(f"📽️ Loading {len(enhanced_movies)} enhanced movies...")
    
    for i, movie_data in enumerate(enhanced_movies):
        print(f"\n🎭 Movie {i+1}: {movie_data['title']}")
        
        # Check if movie has image URLs
        if movie_data.get('poster_path'):
            print(f"   ✅ Poster: {movie_data['poster_path']}")
        else:
            print("   ❌ No poster URL")
            
        if movie_data.get('backdrop_path'):
            print(f"   ✅ Backdrop: {movie_data['backdrop_path']}")
        else:
            print("   ❌ No backdrop URL")
        
        # Create movie in database
        try:
            movie = local_db.create_movie(movie_data)
            print(f"   ✅ Created movie with ID: {movie['movie_id']}")
            
            # Generate showtimes
            local_db.generate_showtimes_for_movie(movie)
            print(f"   ✅ Generated showtimes")
            
        except Exception as e:
            print(f"   ❌ Error creating movie: {e}")
    
    # Verify the data
    print(f"\n📊 Database Status:")
    movies = local_db.get_all_movies()
    print(f"   Movies in database: {len(movies)}")
    
    if movies:
        sample_movie = movies[0]
        print(f"   Sample movie: {sample_movie['title']}")
        print(f"   Has poster: {'poster_path' in sample_movie}")
        print(f"   Has backdrop: {'backdrop_path' in sample_movie}")
        
        if 'poster_path' in sample_movie:
            print(f"   Poster URL: {sample_movie['poster_path']}")
    
    print("\n✅ Enhanced movies loaded successfully!")
    return True

if __name__ == "__main__":
    force_load_enhanced_movies()
