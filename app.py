import os
import json
from datetime import datetime, timedelta
from flask import Flask, request, jsonify, render_template, redirect, url_for, flash, session
from werkzeug.security import generate_password_hash, check_password_hash
from dotenv import load_dotenv
import uuid
from textblob import TextBlob
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import local_db
import movie_api_service

# AWS imports
try:
    import boto3
    from botocore.exceptions import ClientError, NoCredentialsError
    AWS_AVAILABLE = True
    print("✅ AWS SDK (boto3) available")
except ImportError:
    AWS_AVAILABLE = False
    print("⚠️ AWS SDK (boto3) not available - using local database")

# Load environment variables
load_dotenv()

# ---------------------------------------
# Flask App Initialization
# ---------------------------------------
app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'cinemapulse_secret_key_2024')

# ---------------------------------------
# App Configuration
# ---------------------------------------
AWS_REGION_NAME = os.environ.get('AWS_REGION_NAME', 'ap-south-1')

# Email Configuration
SMTP_SERVER = os.environ.get('SMTP_SERVER', 'smtp.gmail.com')
SMTP_PORT = int(os.environ.get('SMTP_PORT', 587))
SENDER_EMAIL = os.environ.get('SENDER_EMAIL')
SENDER_PASSWORD = os.environ.get('SENDER_PASSWORD')
ENABLE_EMAIL = os.environ.get('ENABLE_EMAIL', 'False').lower() == 'true'

# Table Names from .env - Updated for MovieMagic
USERS_TABLE_NAME = os.environ.get('USERS_TABLE_NAME', 'MovieMagic_users')
MOVIES_TABLE_NAME = os.environ.get('MOVIES_TABLE_NAME', 'MovieMagic_movies')
BOOKINGS_TABLE_NAME = os.environ.get('BOOKINGS_TABLE_NAME', 'MovieMagic_bookings')
SHOWTIMES_TABLE_NAME = os.environ.get('SHOWTIMES_TABLE_NAME', 'MovieMagic_showtimes')
REVIEWS_TABLE_NAME = os.environ.get('REVIEWS_TABLE_NAME', 'MovieMagic_reviews')
FEEDBACK_TABLE_NAME = os.environ.get('FEEDBACK_TABLE_NAME', 'MovieMagic_feedback')

# SNS Configuration
SNS_TOPIC_ARN = os.environ.get('SNS_TOPIC_ARN')
ENABLE_SNS = os.environ.get('ENABLE_SNS', 'False').lower() == 'true'

# ---------------------------------------
# AWS DynamoDB Configuration
# ---------------------------------------
USE_AWS = os.environ.get('USE_AWS', 'False').lower() == 'true'

# Initialize AWS services
dynamodb = None
sns = None
movies_table = None
users_table = None
bookings_table = None
showtimes_table = None
reviews_table = None
feedback_table = None

if AWS_AVAILABLE and USE_AWS:
    try:
        # Initialize AWS services
        print("🔄 Initializing AWS services...")

        # Configure AWS credentials
        aws_access_key = os.environ.get('AWS_ACCESS_KEY_ID')
        aws_secret_key = os.environ.get('AWS_SECRET_ACCESS_KEY')

        if aws_access_key and aws_secret_key:
            # Initialize with explicit credentials
            dynamodb = boto3.resource(
                'dynamodb',
                region_name=AWS_REGION_NAME,
                aws_access_key_id=aws_access_key,
                aws_secret_access_key=aws_secret_key
            )
            sns = boto3.client(
                'sns',
                region_name=AWS_REGION_NAME,
                aws_access_key_id=aws_access_key,
                aws_secret_access_key=aws_secret_key
            )
        else:
            # Use default credentials (IAM role, AWS CLI, etc.)
            dynamodb = boto3.resource('dynamodb', region_name=AWS_REGION_NAME)
            sns = boto3.client('sns', region_name=AWS_REGION_NAME)

        # Initialize DynamoDB tables
        movies_table = dynamodb.Table(MOVIES_TABLE_NAME)
        users_table = dynamodb.Table(USERS_TABLE_NAME)
        bookings_table = dynamodb.Table(BOOKINGS_TABLE_NAME)
        showtimes_table = dynamodb.Table(SHOWTIMES_TABLE_NAME)
        reviews_table = dynamodb.Table(REVIEWS_TABLE_NAME)
        feedback_table = dynamodb.Table(FEEDBACK_TABLE_NAME)

        # Test connection
        movies_table.meta.client.describe_table(TableName=MOVIES_TABLE_NAME)
        print("✅ AWS DynamoDB connection successful!")
        print(f"   Region: {AWS_REGION_NAME}")
        print(f"   Tables: {MOVIES_TABLE_NAME}, {USERS_TABLE_NAME}, etc.")

    except ClientError as e:
        print(f"❌ AWS DynamoDB connection failed: {e}")
        print("💡 Falling back to local database")
        USE_AWS = False
        dynamodb = None
        sns = None
    except NoCredentialsError:
        print("❌ AWS credentials not found")
        print("💡 Falling back to local database")
        USE_AWS = False
        dynamodb = None
        sns = None
    except Exception as e:
        print(f"❌ AWS initialization error: {e}")
        print("💡 Falling back to local database")
        USE_AWS = False
        dynamodb = None
        sns = None
else:
    print("💡 Using local database (AWS disabled or not available)")
    USE_AWS = False

# ---------------------------------------
# Database Initialization
# ---------------------------------------
if USE_AWS and dynamodb:
    print("🎬 Using AWS DynamoDB backend")
    # Initialize AWS tables with sample data if needed
    try:
        # Check if tables have data, if not, populate with sample data
        response = movies_table.scan(Limit=1)
        if not response.get('Items'):
            print("📊 Populating AWS tables with sample data...")
            # You can add code here to populate AWS tables
    except Exception as e:
        print(f"⚠️ Error checking AWS tables: {e}")
else:
    print("🎬 Using local database backend")
    # Initialize local database
    local_db.initialize_sample_data()

# ---------------------------------------
# Database Abstraction Functions
# ---------------------------------------
def get_all_movies():
    """Get all movies from database (AWS or local)"""
    if USE_AWS and movies_table:
        try:
            response = movies_table.scan()
            return response.get('Items', [])
        except Exception as e:
            print(f"AWS Error: {e}")
            return local_db.get_all_movies()
    else:
        return local_db.get_all_movies()

def get_movie_by_id(movie_id):
    """Get movie by ID from database (AWS or local)"""
    if USE_AWS and movies_table:
        try:
            response = movies_table.get_item(Key={'movie_id': movie_id})
            return response.get('Item')
        except Exception as e:
            print(f"AWS Error: {e}")
            return local_db.get_movie_by_id(movie_id)
    else:
        return local_db.get_movie_by_id(movie_id)

def create_user(user_data):
    """Create user in database (AWS or local)"""
    if USE_AWS and users_table:
        try:
            users_table.put_item(Item=user_data)
            return user_data
        except Exception as e:
            print(f"AWS Error: {e}")
            return local_db.create_user(user_data)
    else:
        return local_db.create_user(user_data)

def get_user_by_email(email):
    """Get user by email from database (AWS or local)"""
    if USE_AWS and users_table:
        try:
            response = users_table.scan(
                FilterExpression='email = :email',
                ExpressionAttributeValues={':email': email}
            )
            items = response.get('Items', [])
            return items[0] if items else None
        except Exception as e:
            print(f"AWS Error: {e}")
            return local_db.get_user_by_email(email)
    else:
        return local_db.get_user_by_email(email)

def create_booking(booking_data):
    """Create booking in database (AWS or local)"""
    if USE_AWS and bookings_table:
        try:
            bookings_table.put_item(Item=booking_data)
            return booking_data
        except Exception as e:
            print(f"AWS Error: {e}")
            return local_db.create_booking(booking_data)
    else:
        return local_db.create_booking(booking_data)

def get_user_bookings(user_id):
    """Get user bookings from database (AWS or local)"""
    if USE_AWS and bookings_table:
        try:
            response = bookings_table.scan(
                FilterExpression='user_id = :user_id',
                ExpressionAttributeValues={':user_id': user_id}
            )
            return response.get('Items', [])
        except Exception as e:
            print(f"AWS Error: {e}")
            return local_db.get_user_bookings(user_id)
    else:
        return local_db.get_user_bookings(user_id)

# ---------------------------------------
# Utility Functions
# ---------------------------------------
def analyze_sentiment(text):
    """Analyze sentiment of text using TextBlob"""
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    
    if polarity > 0.1:
        return 'positive', polarity
    elif polarity < -0.1:
        return 'negative', polarity
    else:
        return 'neutral', polarity

def send_sns_alert(message, subject):
    """Send SNS alert for negative feedback"""
    if ENABLE_SNS and SNS_TOPIC_ARN:
        try:
            sns.publish(
                TopicArn=SNS_TOPIC_ARN,
                Message=message,
                Subject=subject
            )
            return True
        except Exception as e:
            print(f"SNS Error: {e}")
            return False
    return False

def send_email_notification(to_email, subject, body):
    """Send email notification"""
    if not ENABLE_EMAIL or not SENDER_EMAIL or not SENDER_PASSWORD:
        return False

    try:
        msg = MIMEMultipart()
        msg['From'] = SENDER_EMAIL
        msg['To'] = to_email
        msg['Subject'] = subject

        msg.attach(MIMEText(body, 'html'))

        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.send_message(msg)
        server.quit()
        return True
    except Exception as e:
        print(f"Email Error: {e}")
        return False

def send_booking_confirmation_email(user_email, username, booking_details):
    """Send booking confirmation email to user"""
    subject = f"MovieMagic - Booking Confirmation #{booking_details['booking_id'][:8]}"

    body = f"""
    <html>
    <body style="font-family: Arial, sans-serif; max-width: 600px; margin: 0 auto;">
        <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 20px; text-align: center;">
            <h1>🎬 MovieMagic</h1>
            <h2>Booking Confirmation</h2>
        </div>

        <div style="padding: 20px; background: #f9f9f9;">
            <h3>Hello {username}!</h3>
            <p>Your movie booking has been confirmed. Here are your ticket details:</p>

            <div style="background: white; padding: 15px; border-radius: 8px; margin: 15px 0;">
                <h4>🎭 {booking_details['movie_title']}</h4>
                <p><strong>📅 Date:</strong> {booking_details['show_date']}</p>
                <p><strong>🕐 Time:</strong> {booking_details['show_time']}</p>
                <p><strong>🎫 Seats:</strong> {booking_details['seats']}</p>
                <p><strong>💰 Total Amount:</strong> ₹{booking_details['total_amount']}</p>
                <p><strong>🎟️ Booking ID:</strong> {booking_details['booking_id']}</p>
            </div>

            <p>Please arrive 15 minutes before the show time. Show this email at the counter for entry.</p>
            <p>Thank you for choosing MovieMagic!</p>
        </div>

        <div style="background: #333; color: white; padding: 15px; text-align: center;">
            <p>&copy; 2024 MovieMagic. All rights reserved.</p>
        </div>
    </body>
    </html>
    """

    return send_email_notification(user_email, subject, body)

def login_required(f):
    """Decorator for routes that require login"""
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    decorated_function.__name__ = f.__name__
    return decorated_function

def admin_required(f):
    """Decorator for admin-only routes"""
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session or session.get('user_role') != 'admin':
            flash('Admin access required')
            return redirect(url_for('dashboard'))
        return f(*args, **kwargs)
    decorated_function.__name__ = f.__name__
    return decorated_function

# ---------------------------------------
# Authentication Routes
# ---------------------------------------
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        data = request.form if request.form else request.get_json()

        username = data.get('username')
        email = data.get('email')
        password = data.get('password')
        role = data.get('role', 'customer')

        if not all([username, email, password]):
            flash('All fields are required')
            return render_template('register.html') if request.form else jsonify({'error': 'All fields required'}), 400

        # Check if user already exists
        try:
            existing_user = local_db.get_user_by_email(email)
            if existing_user:
                flash('User already exists')
                return render_template('register.html') if request.form else jsonify({'error': 'User exists'}), 409
        except Exception as e:
            print(f"❌ Error checking existing user: {e}")
            flash('Database error')
            return render_template('register.html') if request.form else jsonify({'error': str(e)}), 500

        # Create new user
        hashed_password = generate_password_hash(password)

        try:
            user_data = {
                'email': email,
                'username': username,
                'password': hashed_password,
                'role': role,
                'is_active': True
            }
            user = local_db.create_user(user_data)

            flash('Registration successful')
            if request.form:
                return redirect(url_for('login'))
            else:
                return jsonify({'message': 'User created successfully', 'user_id': user['user_id']}), 201

        except Exception as e:
            print(f"❌ Error saving user: {e}")
            flash('Registration failed')
            return render_template('register.html') if request.form else jsonify({'error': str(e)}), 500

    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        data = request.form if request.form else request.get_json()
        
        email = data.get('email')
        password = data.get('password')
        
        if not all([email, password]):
            flash('Email and password required')
            return render_template('login.html') if request.form else jsonify({'error': 'Missing credentials'}), 400
        
        try:
            user = local_db.get_user_by_email(email)
            if not user:
                flash('Invalid credentials')
                return render_template('login.html') if request.form else jsonify({'error': 'Invalid credentials'}), 401

            if not user.get('is_active', True):
                flash('Account deactivated')
                return render_template('login.html') if request.form else jsonify({'error': 'Account deactivated'}), 401

            if check_password_hash(user['password'], password):
                session['user_id'] = user['user_id']
                session['username'] = user['username']
                session['email'] = user['email']
                session['user_role'] = user.get('role', 'customer')

                if request.form:
                    return redirect(url_for('dashboard'))
                else:
                    return jsonify({
                        'message': 'Login successful',
                        'user': {
                            'user_id': user['user_id'],
                            'username': user['username'],
                            'email': user['email'],
                            'role': user.get('role', 'customer')
                        }
                    }), 200
            else:
                flash('Invalid credentials')
                return render_template('login.html') if request.form else jsonify({'error': 'Invalid credentials'}), 401

        except Exception as e:
            flash('Login failed')
            return render_template('login.html') if request.form else jsonify({'error': str(e)}), 500
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('Logged out successfully')
    return redirect(url_for('index'))

# ---------------------------------------
# Dashboard Routes
# ---------------------------------------
@app.route('/dashboard')
@login_required
def dashboard():
    user_role = session.get('user_role', 'customer')
    
    if user_role == 'admin':
        return redirect(url_for('admin_dashboard'))
    else:
        return redirect(url_for('customer_dashboard'))

@app.route('/customer/dashboard')
@login_required
def customer_dashboard():
    try:
        # Get recent movies
        movies_response = movies_table.scan(Limit=10)
        movies = movies_response.get('Items', [])
        
        # Get user's recent reviews
        user_reviews_response = reviews_table.query(
            IndexName='UserIndex',
            KeyConditionExpression='user_id = :user_id',
            ExpressionAttributeValues={':user_id': session['user_id']},
            Limit=5,
            ScanIndexForward=False
        )
        user_reviews = user_reviews_response.get('Items', [])
        
        return render_template('customer_dashboard.html', 
                             movies=movies, 
                             user_reviews=user_reviews)
    except Exception as e:
        flash(f'Error loading dashboard: {str(e)}')
        return render_template('customer_dashboard.html', movies=[], user_reviews=[])

@app.route('/admin/dashboard')
@admin_required
def admin_dashboard():
    try:
        # Get recent reviews with sentiment analysis
        reviews_response = reviews_table.scan(Limit=20)
        reviews = reviews_response.get('Items', [])
        
        # Get feedback stats
        feedback_response = feedback_table.scan()
        feedback_items = feedback_response.get('Items', [])
        
        # Calculate sentiment statistics
        sentiment_stats = {'positive': 0, 'negative': 0, 'neutral': 0}
        for review in reviews:
            sentiment = review.get('sentiment', 'neutral')
            sentiment_stats[sentiment] += 1
        
        # Get negative feedback count
        negative_feedback = [f for f in feedback_items if f.get('sentiment') == 'negative']
        
        return render_template('admin_dashboard.html', 
                             reviews=reviews,
                             sentiment_stats=sentiment_stats,
                             negative_feedback=negative_feedback,
                             total_reviews=len(reviews))
    except Exception as e:
        flash(f'Error loading admin dashboard: {str(e)}')
        return render_template('admin_dashboard.html', 
                             reviews=[], 
                             sentiment_stats={'positive': 0, 'negative': 0, 'neutral': 0},
                             negative_feedback=[],
                             total_reviews=0)

# ---------------------------------------
# Movie Routes
# ---------------------------------------
@app.route('/movies')
@login_required
def movies():
    try:
        response = movies_table.scan()
        movies_list = response.get('Items', [])
        return render_template('movies.html', movies=movies_list)
    except Exception as e:
        flash(f'Error loading movies: {str(e)}')
        return render_template('movies.html', movies=[])

@app.route('/admin/movies/add', methods=['GET', 'POST'])
@admin_required
def add_movie():
    if request.method == 'POST':
        data = request.form if request.form else request.get_json()
        
        title = data.get('title')
        genre = data.get('genre')
        director = data.get('director')
        release_date = data.get('release_date')
        description = data.get('description', '')
        
        if not all([title, genre, director, release_date]):
            flash('All required fields must be filled')
            return render_template('add_movie.html') if request.form else jsonify({'error': 'Missing required fields'}), 400
        
        movie_id = str(uuid.uuid4())
        
        try:
            movies_table.put_item(Item={
                'movie_id': movie_id,
                'title': title,
                'genre': genre,
                'director': director,
                'release_date': release_date,
                'description': description,
                'created_at': datetime.now().isoformat(),
                'created_by': session['user_id']
            })
            
            flash('Movie added successfully')
            if request.form:
                return redirect(url_for('movies'))
            else:
                return jsonify({'message': 'Movie added successfully', 'movie_id': movie_id}), 201
                
        except Exception as e:
            flash('Failed to add movie')
            return render_template('add_movie.html') if request.form else jsonify({'error': str(e)}), 500
    
    return render_template('add_movie.html')

# ---------------------------------------
# Review Routes
# ---------------------------------------
from decimal import Decimal  # ✅ Add this import at the top

@app.route('/movie/<movie_id>/review', methods=['GET', 'POST'])
@login_required
def add_review(movie_id):
    if request.method == 'POST':
        try:
            data = request.form if request.form else request.get_json()

            rating = data.get('rating')
            comment = data.get('comment', '')

            if not rating:
                flash('Rating is required')
                return render_template('add_review.html', movie_id=movie_id) if request.form else jsonify({'error': 'Rating required'}), 400

            # Analyze sentiment
            sentiment, sentiment_score = analyze_sentiment(comment) if comment else ('neutral', 0)

            review_id = str(uuid.uuid4())

            # Save review to DynamoDB
            reviews_table.put_item(Item={
                'review_id': review_id,
                'movie_id': movie_id,
                'user_id': session['user_id'],
                'username': session['username'],
                'rating': int(rating),
                'comment': comment,
                'sentiment': sentiment,
                'sentiment_score': Decimal(str(sentiment_score)),  # ✅ Fixed here
                'created_at': datetime.now().isoformat()
            })

            # Optional SNS Alert
            if sentiment == 'negative' and sentiment_score < -0.5:
                alert_message = f"Negative review detected!\nMovie ID: {movie_id}\nUser: {session['username']}\nRating: {rating}/5\nComment: {comment[:100]}..."
                send_sns_alert(alert_message, "Negative Movie Review Alert")

            flash('Review added successfully')
            if request.form:
                return redirect(url_for('movies'))
            else:
                return jsonify({'message': 'Review added successfully', 'review_id': review_id}), 201

        except Exception as e:
            print(f"❌ Error adding review: {e}")
            flash('Failed to add review')
            return render_template('add_review.html', movie_id=movie_id) if request.form else jsonify({'error': str(e)}), 500

    # GET request: fetch movie info
    try:
        movie_response = movies_table.get_item(Key={'movie_id': movie_id})
        movie = movie_response.get('Item')

        if not movie:
            flash('Movie not found')
            return redirect(url_for('movies'))

        return render_template('add_review.html', movie=movie)

    except Exception as e:
        print(f"❌ Error loading movie for review page: {e}")
        flash('Error loading movie details')
        return redirect(url_for('movies'))

@app.route('/movie/<movie_id>/reviews')
@login_required
def movie_reviews(movie_id):
    try:
        # Fetch movie details
        movie_response = movies_table.get_item(Key={'movie_id': movie_id})
        movie = movie_response.get('Item')

        if not movie:
            flash('Movie not found')
            return redirect(url_for('movies'))

        # Fetch reviews for the movie using GSI
        reviews_response = reviews_table.query(
            IndexName='MovieIndex',
            KeyConditionExpression='movie_id = :movie_id',
            ExpressionAttributeValues={':movie_id': movie_id},
            ScanIndexForward=False
        )
        reviews = reviews_response.get('Items', [])

        return render_template('movie_reviews.html', movie=movie, reviews=reviews)

    except Exception as e:
        print(f"❌ Error loading reviews: {e}")
        flash('Error loading reviews')
        return redirect(url_for('movies'))


# ---------------------------------------
# Feedback Routes
# ---------------------------------------
@app.route('/feedback', methods=['GET', 'POST'])
@login_required
def feedback():
    if request.method == 'POST':
        data = request.form if request.form else request.get_json()
        
        feedback_type = data.get('feedback_type', 'general')
        subject = data.get('subject')
        message = data.get('message')
        
        if not all([subject, message]):
            flash('Subject and message are required')
            return render_template('feedback.html') if request.form else jsonify({'error': 'Missing required fields'}), 400
        
        # Analyze sentiment
        sentiment, sentiment_score = analyze_sentiment(message)
        
        feedback_id = str(uuid.uuid4())
        
        try:
            # Add feedback to database
            feedback_table.put_item(Item={
                'feedback_id': feedback_id,
                'user_id': session['user_id'],
                'username': session['username'],
                'feedback_type': feedback_type,
                'subject': subject,
                'message': message,
                'sentiment': sentiment,
                'sentiment_score': float(sentiment_score),
                'status': 'open',
                'created_at': datetime.now().isoformat()
            })
            
            # Send alert for negative feedback
            if sentiment == 'negative':
                alert_message = f"Negative feedback received!\nType: {feedback_type}\nUser: {session['username']}\nSubject: {subject}\nMessage: {message[:100]}..."
                send_sns_alert(alert_message, "Negative Customer Feedback Alert")
            
            flash('Feedback submitted successfully')
            if request.form:
                return redirect(url_for('dashboard'))
            else:
                return jsonify({'message': 'Feedback submitted successfully', 'feedback_id': feedback_id}), 201
                
        except Exception as e:
            flash('Failed to submit feedback')
            return render_template('feedback.html') if request.form else jsonify({'error': str(e)}), 500
    
    return render_template('feedback.html')

# ---------------------------------------
# MovieMagic Booking Routes
# ---------------------------------------
@app.route('/home')
@login_required
def home():
    """Main home page showing current movies and showtimes"""
    try:
        # Get current movies with showtimes
        movies_response = movies_table.scan()
        movies = movies_response.get('Items', [])

        # Get showtimes for each movie
        for movie in movies:
            try:
                showtimes_response = showtimes_table.query(
                    IndexName='MovieIndex',
                    KeyConditionExpression='movie_id = :movie_id',
                    FilterExpression='show_date >= :today',
                    ExpressionAttributeValues={
                        ':movie_id': movie['movie_id'],
                        ':today': datetime.now().strftime('%Y-%m-%d')
                    }
                )
                movie['showtimes'] = showtimes_response.get('Items', [])
            except:
                movie['showtimes'] = []

        return render_template('home.html', movies=movies)
    except Exception as e:
        flash(f'Error loading movies: {str(e)}')
        return render_template('home.html', movies=[])

@app.route('/search')
@login_required
def search_movies():
    """Search movies with filters"""
    query = request.args.get('q', '')
    genre = request.args.get('genre', '')

    try:
        if query or genre:
            # Perform search/filter
            response = movies_table.scan()
            movies = response.get('Items', [])

            # Filter results
            if query:
                movies = [m for m in movies if query.lower() in m.get('title', '').lower()]
            if genre:
                movies = [m for m in movies if genre.lower() in m.get('genre', '').lower()]
        else:
            # Show all movies
            response = movies_table.scan()
            movies = response.get('Items', [])

        # Add showtimes to each movie
        for movie in movies:
            try:
                showtimes_response = showtimes_table.query(
                    IndexName='MovieIndex',
                    KeyConditionExpression='movie_id = :movie_id',
                    FilterExpression='show_date >= :today',
                    ExpressionAttributeValues={
                        ':movie_id': movie['movie_id'],
                        ':today': datetime.now().strftime('%Y-%m-%d')
                    }
                )
                movie['showtimes'] = showtimes_response.get('Items', [])
            except:
                movie['showtimes'] = []

        return render_template('search_results.html', movies=movies, query=query, genre=genre)
    except Exception as e:
        flash(f'Search error: {str(e)}')
        return render_template('search_results.html', movies=[], query=query, genre=genre)

@app.route('/booking/<movie_id>/<showtime_id>')
@login_required
def booking_form(movie_id, showtime_id):
    """Show booking form for specific movie and showtime"""
    try:
        # Get movie details
        movie_response = movies_table.get_item(Key={'movie_id': movie_id})
        movie = movie_response.get('Item')

        # Get showtime details
        showtime_response = showtimes_table.get_item(Key={'showtime_id': showtime_id})
        showtime = showtime_response.get('Item')

        if not movie or not showtime:
            flash('Movie or showtime not found')
            return redirect(url_for('home'))

        # Get existing bookings for this showtime to show occupied seats
        bookings_response = bookings_table.query(
            IndexName='ShowtimeIndex',
            KeyConditionExpression='showtime_id = :showtime_id',
            ExpressionAttributeValues={':showtime_id': showtime_id}
        )
        existing_bookings = bookings_response.get('Items', [])

        # Extract occupied seats
        occupied_seats = []
        for booking in existing_bookings:
            occupied_seats.extend(booking.get('seats', []))

        return render_template('booking_form.html',
                             movie=movie,
                             showtime=showtime,
                             occupied_seats=occupied_seats)
    except Exception as e:
        flash(f'Error loading booking form: {str(e)}')
        return redirect(url_for('home'))

@app.route('/book', methods=['POST'])
@login_required
def process_booking():
    """Process the booking request"""
    try:
        data = request.form

        movie_id = data.get('movie_id')
        showtime_id = data.get('showtime_id')
        selected_seats = data.getlist('seats')
        total_amount = float(data.get('total_amount', 0))

        if not all([movie_id, showtime_id, selected_seats]):
            flash('Missing booking information')
            return redirect(url_for('home'))

        # Generate booking ID
        booking_id = str(uuid.uuid4())

        # Get movie and showtime details for confirmation
        movie_response = movies_table.get_item(Key={'movie_id': movie_id})
        movie = movie_response.get('Item')

        showtime_response = showtimes_table.get_item(Key={'showtime_id': showtime_id})
        showtime = showtime_response.get('Item')

        # Create booking record
        booking_data = {
            'booking_id': booking_id,
            'user_id': session['user_id'],
            'username': session['username'],
            'email': session['email'],
            'movie_id': movie_id,
            'movie_title': movie.get('title', ''),
            'showtime_id': showtime_id,
            'show_date': showtime.get('show_date', ''),
            'show_time': showtime.get('show_time', ''),
            'seats': selected_seats,
            'total_amount': total_amount,
            'booking_status': 'confirmed',
            'created_at': datetime.now().isoformat()
        }

        # Save booking to database
        bookings_table.put_item(Item=booking_data)

        # Send confirmation email
        send_booking_confirmation_email(session['email'], session['username'], booking_data)

        flash('Booking confirmed successfully!')
        return redirect(url_for('view_ticket', booking_id=booking_id))

    except Exception as e:
        flash(f'Booking failed: {str(e)}')
        return redirect(url_for('home'))

@app.route('/ticket/<booking_id>')
@login_required
def view_ticket(booking_id):
    """Display ticket details"""
    try:
        # Get booking details
        booking_response = bookings_table.get_item(Key={'booking_id': booking_id})
        booking = booking_response.get('Item')

        if not booking or booking.get('user_id') != session['user_id']:
            flash('Ticket not found')
            return redirect(url_for('home'))

        return render_template('ticket.html', booking=booking)
    except Exception as e:
        flash(f'Error loading ticket: {str(e)}')
        return redirect(url_for('home'))

@app.route('/my-bookings')
@login_required
def my_bookings():
    """Show user's booking history"""
    try:
        bookings_response = bookings_table.query(
            IndexName='UserIndex',
            KeyConditionExpression='user_id = :user_id',
            ExpressionAttributeValues={':user_id': session['user_id']},
            ScanIndexForward=False
        )
        bookings = bookings_response.get('Items', [])

        return render_template('my_bookings.html', bookings=bookings)
    except Exception as e:
        flash(f'Error loading bookings: {str(e)}')
        return render_template('my_bookings.html', bookings=[])

# ---------------------------------------
# API Routes for Real-time Data
# ---------------------------------------
@app.route('/api/sentiment-stats')
@admin_required
def api_sentiment_stats():
    try:
        # Get recent reviews (last 30 days)
        thirty_days_ago = (datetime.now() - timedelta(days=30)).isoformat()
        
        response = reviews_table.scan(
            FilterExpression='created_at > :date',
            ExpressionAttributeValues={':date': thirty_days_ago}
        )
        reviews = response.get('Items', [])
        
        sentiment_stats = {'positive': 0, 'negative': 0, 'neutral': 0}
        for review in reviews:
            sentiment = review.get('sentiment', 'neutral')
            sentiment_stats[sentiment] += 1
        
        return jsonify(sentiment_stats)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/recent-feedback')
@admin_required
def api_recent_feedback():
    try:
        response = feedback_table.scan(Limit=10)
        feedback_items = response.get('Items', [])
        
        # Sort by created_at descending
        feedback_items.sort(key=lambda x: x.get('created_at', ''), reverse=True)
        
        return jsonify(feedback_items)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/reviews/recent')
@login_required
def api_recent_reviews():
    try:
        response = reviews_table.scan(Limit=20)
        reviews = response.get('Items', [])
        
        # Sort by created_at descending
        reviews.sort(key=lambda x: x.get('created_at', ''), reverse=True)
        
        return jsonify(reviews)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ---------------------------------------
# Error Handlers
# ---------------------------------------
@app.errorhandler(404)
def not_found(error):
    return render_template('error.html', error='Page not found'), 404

@app.errorhandler(500)
def internal_error(error):
    return render_template('error.html', error='Internal server error'), 500

# ---------------------------------------
# Main
# ---------------------------------------
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
