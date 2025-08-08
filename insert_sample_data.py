#!/usr/bin/env python3
"""
Sample Data Insertion Script for MovieMagic
Populates the database with sample movies, showtimes, and test users.
"""

import boto3
import os
from dotenv import load_dotenv
import uuid
from datetime import datetime, timedelta
from werkzeug.security import generate_password_hash

# Load environment variables
load_dotenv()

# AWS Configuration
AWS_REGION_NAME = os.environ.get('AWS_REGION_NAME', 'ap-south-1')

# Table Names
USERS_TABLE_NAME = os.environ.get('USERS_TABLE_NAME', 'MovieMagic_users')
MOVIES_TABLE_NAME = os.environ.get('MOVIES_TABLE_NAME', 'MovieMagic_movies')
SHOWTIMES_TABLE_NAME = os.environ.get('SHOWTIMES_TABLE_NAME', 'MovieMagic_showtimes')

def create_dynamodb_resource():
    """Create DynamoDB resource"""
    return boto3.resource('dynamodb', region_name=AWS_REGION_NAME)

def insert_sample_users(dynamodb):
    """Insert sample users for testing"""
    print("👥 Inserting sample users...")
    
    users_table = dynamodb.Table(USERS_TABLE_NAME)
    
    sample_users = [
        {
            'user_id': str(uuid.uuid4()),
            'email': 'customer@moviemagic.com',
            'username': 'MovieLover',
            'password': generate_password_hash('customer123'),
            'role': 'customer',
            'phone': '+91-9876543210',
            'created_at': datetime.now().isoformat(),
            'is_active': True
        },
        {
            'user_id': str(uuid.uuid4()),
            'email': 'admin@moviemagic.com',
            'username': 'CinemaManager',
            'password': generate_password_hash('admin123'),
            'role': 'admin',
            'phone': '+91-9876543211',
            'created_at': datetime.now().isoformat(),
            'is_active': True
        },
        {
            'user_id': str(uuid.uuid4()),
            'email': 'john.doe@example.com',
            'username': 'JohnDoe',
            'password': generate_password_hash('password123'),
            'role': 'customer',
            'phone': '+91-9876543212',
            'created_at': datetime.now().isoformat(),
            'is_active': True
        },
        {
            'user_id': str(uuid.uuid4()),
            'email': 'jane.smith@example.com',
            'username': 'JaneSmith',
            'password': generate_password_hash('password123'),
            'role': 'customer',
            'phone': '+91-9876543213',
            'created_at': datetime.now().isoformat(),
            'is_active': True
        }
    ]
    
    for user in sample_users:
        try:
            users_table.put_item(Item=user)
            print(f"   ✅ Created user: {user['username']} ({user['email']})")
        except Exception as e:
            print(f"   ❌ Error creating user {user['username']}: {str(e)}")

def insert_sample_movies(dynamodb):
    """Insert sample movies"""
    print("🎬 Inserting sample movies...")
    
    movies_table = dynamodb.Table(MOVIES_TABLE_NAME)
    
    sample_movies = [
        {
            'movie_id': str(uuid.uuid4()),
            'title': 'Avengers: Endgame',
            'genre': 'action',
            'director': 'Anthony Russo, Joe Russo',
            'release_date': '2019-04-26',
            'description': 'The epic conclusion to the Infinity Saga that became a defining moment in cinematic history. After the devastating events of Avengers: Infinity War, the universe is in ruins.',
            'duration': 181,
            'rating': 'PG-13',
            'language': 'English',
            'created_at': datetime.now().isoformat(),
            'is_active': True
        },
        {
            'movie_id': str(uuid.uuid4()),
            'title': 'The Dark Knight',
            'genre': 'action',
            'director': 'Christopher Nolan',
            'release_date': '2008-07-18',
            'description': 'Batman raises the stakes in his war on crime with the help of Lt. Jim Gordon and District Attorney Harvey Dent, but a psychopathic criminal mastermind known as the Joker threatens to undermine their efforts.',
            'duration': 152,
            'rating': 'PG-13',
            'language': 'English',
            'created_at': datetime.now().isoformat(),
            'is_active': True
        },
        {
            'movie_id': str(uuid.uuid4()),
            'title': 'Inception',
            'genre': 'sci-fi',
            'director': 'Christopher Nolan',
            'release_date': '2010-07-16',
            'description': 'A thief who steals corporate secrets through dream-sharing technology is given the inverse task of planting an idea into the mind of a C.E.O.',
            'duration': 148,
            'rating': 'PG-13',
            'language': 'English',
            'created_at': datetime.now().isoformat(),
            'is_active': True
        },
        {
            'movie_id': str(uuid.uuid4()),
            'title': 'The Shawshank Redemption',
            'genre': 'drama',
            'director': 'Frank Darabont',
            'release_date': '1994-09-23',
            'description': 'Two imprisoned men bond over a number of years, finding solace and eventual redemption through acts of common decency.',
            'duration': 142,
            'rating': 'R',
            'language': 'English',
            'created_at': datetime.now().isoformat(),
            'is_active': True
        },
        {
            'movie_id': str(uuid.uuid4()),
            'title': 'Pulp Fiction',
            'genre': 'thriller',
            'director': 'Quentin Tarantino',
            'release_date': '1994-10-14',
            'description': 'The lives of two mob hitmen, a boxer, a gangster and his wife intertwine in four tales of violence and redemption.',
            'duration': 154,
            'rating': 'R',
            'language': 'English',
            'created_at': datetime.now().isoformat(),
            'is_active': True
        },
        {
            'movie_id': str(uuid.uuid4()),
            'title': 'The Godfather',
            'genre': 'drama',
            'director': 'Francis Ford Coppola',
            'release_date': '1972-03-24',
            'description': 'The aging patriarch of an organized crime dynasty transfers control of his clandestine empire to his reluctant son.',
            'duration': 175,
            'rating': 'R',
            'language': 'English',
            'created_at': datetime.now().isoformat(),
            'is_active': True
        },
        {
            'movie_id': str(uuid.uuid4()),
            'title': 'Forrest Gump',
            'genre': 'comedy',
            'director': 'Robert Zemeckis',
            'release_date': '1994-07-06',
            'description': 'The presidencies of Kennedy and Johnson, the Vietnam War, the Watergate scandal and other historical events unfold from the perspective of an Alabama man with an IQ of 75.',
            'duration': 142,
            'rating': 'PG-13',
            'language': 'English',
            'created_at': datetime.now().isoformat(),
            'is_active': True
        },
        {
            'movie_id': str(uuid.uuid4()),
            'title': 'The Matrix',
            'genre': 'sci-fi',
            'director': 'Lana Wachowski, Lilly Wachowski',
            'release_date': '1999-03-31',
            'description': 'A computer programmer is led to fight an underground war against powerful computers who have constructed his entire reality with a system called the Matrix.',
            'duration': 136,
            'rating': 'R',
            'language': 'English',
            'created_at': datetime.now().isoformat(),
            'is_active': True
        },
        {
            'movie_id': str(uuid.uuid4()),
            'title': 'Goodfellas',
            'genre': 'thriller',
            'director': 'Martin Scorsese',
            'release_date': '1990-09-21',
            'description': 'The story of Henry Hill and his life in the mob, covering his relationship with his wife Karen Hill and his mob partners Jimmy Conway and Tommy DeVito.',
            'duration': 146,
            'rating': 'R',
            'language': 'English',
            'created_at': datetime.now().isoformat(),
            'is_active': True
        },
        {
            'movie_id': str(uuid.uuid4()),
            'title': 'The Lion King',
            'genre': 'comedy',
            'director': 'Roger Allers, Rob Minkoff',
            'release_date': '1994-06-24',
            'description': 'Lion prince Simba and his father are targeted by his bitter uncle, who wants to ascend the throne himself.',
            'duration': 88,
            'rating': 'G',
            'language': 'English',
            'created_at': datetime.now().isoformat(),
            'is_active': True
        }
    ]
    
    movie_ids = []
    for movie in sample_movies:
        try:
            movies_table.put_item(Item=movie)
            movie_ids.append(movie['movie_id'])
            print(f"   ✅ Created movie: {movie['title']} ({movie['genre']})")
        except Exception as e:
            print(f"   ❌ Error creating movie {movie['title']}: {str(e)}")
    
    return movie_ids

def insert_sample_showtimes(dynamodb, movie_ids):
    """Insert sample showtimes for movies"""
    print("🕐 Inserting sample showtimes...")
    
    showtimes_table = dynamodb.Table(SHOWTIMES_TABLE_NAME)
    
    # Generate showtimes for the next 7 days
    show_times = ['10:00', '13:30', '16:45', '20:00', '22:30']
    
    for i in range(7):  # Next 7 days
        show_date = (datetime.now() + timedelta(days=i)).strftime('%Y-%m-%d')
        
        for movie_id in movie_ids:
            # Each movie gets 3-5 showtimes per day
            num_shows = 3 if i > 3 else 5  # Fewer shows for later dates
            
            for j in range(num_shows):
                showtime = {
                    'showtime_id': str(uuid.uuid4()),
                    'movie_id': movie_id,
                    'show_date': show_date,
                    'show_time': show_times[j],
                    'theater_name': 'MovieMagic Cinema Hall',
                    'screen_number': f'Screen {(j % 3) + 1}',
                    'total_seats': 80,
                    'available_seats': 80,
                    'ticket_price': 150.0,
                    'created_at': datetime.now().isoformat(),
                    'is_active': True
                }
                
                try:
                    showtimes_table.put_item(Item=showtime)
                except Exception as e:
                    print(f"   ❌ Error creating showtime: {str(e)}")
        
        print(f"   ✅ Created showtimes for {show_date}")

def main():
    """Main function to insert all sample data"""
    print("🎬 MovieMagic Sample Data Insertion")
    print("=" * 50)
    
    try:
        dynamodb = create_dynamodb_resource()
        print(f"🔗 Connected to DynamoDB in region: {AWS_REGION_NAME}")
        
        # Insert sample data
        insert_sample_users(dynamodb)
        print()
        
        movie_ids = insert_sample_movies(dynamodb)
        print()
        
        if movie_ids:
            insert_sample_showtimes(dynamodb, movie_ids)
        
        print("\n" + "=" * 50)
        print("🎉 Sample Data Insertion Complete!")
        print("\n📋 Test Credentials:")
        print("   Customer: customer@moviemagic.com / customer123")
        print("   Admin: admin@moviemagic.com / admin123")
        print("   User: john.doe@example.com / password123")
        print("   User: jane.smith@example.com / password123")
        
        print(f"\n🎬 Inserted {len(movie_ids)} movies with showtimes")
        print("🚀 Ready to test the MovieMagic application!")
        
    except Exception as e:
        print(f"❌ Error inserting sample data: {str(e)}")
        print("Please ensure DynamoDB tables are created first.")

if __name__ == "__main__":
    main()
