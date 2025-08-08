#!/usr/bin/env python3
"""
Simple MovieMagic Flask App with Local Database
"""

from flask import Flask, request, render_template, redirect, url_for, flash, session, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
import local_db
import sms_service
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'moviemagic-secret-key-2024')

# Razorpay Configuration
RAZORPAY_KEY_ID = os.environ.get('RAZORPAY_KEY_ID', 'rzp_test_demo_key')
RAZORPAY_KEY_SECRET = os.environ.get('RAZORPAY_KEY_SECRET', 'demo_secret')

# Initialize sample data
local_db.initialize_sample_data()

def login_required(f):
    """Decorator to require login"""
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please login to access this page')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    decorated_function.__name__ = f.__name__
    return decorated_function

@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    """User registration"""
    if request.method == 'GET':
        return render_template('register.html')
    
    # Handle POST request
    username = request.form.get('username')
    email = request.form.get('email')
    password = request.form.get('password')
    role = request.form.get('role', 'customer')
    
    if not all([username, email, password]):
        flash('All fields are required')
        return render_template('register.html')
    
    # Check if user already exists
    existing_user = local_db.get_user_by_email(email)
    if existing_user:
        flash('User already exists')
        return render_template('register.html')
    
    # Create new user
    try:
        hashed_password = generate_password_hash(password)
        user_data = {
            'email': email,
            'username': username,
            'password': hashed_password,
            'role': role,
            'is_active': True
        }
        user = local_db.create_user(user_data)
        flash('Registration successful! Please login.')
        return redirect(url_for('login'))
    except Exception as e:
        print(f"Error creating user: {e}")
        flash('Registration failed')
        return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    """User login"""
    if request.method == 'GET':
        return render_template('login.html')
    
    # Handle POST request
    email = request.form.get('email')
    password = request.form.get('password')
    
    if not all([email, password]):
        flash('Email and password required')
        return render_template('login.html')
    
    # Check user credentials
    try:
        user = local_db.get_user_by_email(email)
        if not user:
            flash('Invalid credentials')
            return render_template('login.html')
        
        if not check_password_hash(user['password'], password):
            flash('Invalid credentials')
            return render_template('login.html')
        
        # Set session
        session['user_id'] = user['user_id']
        session['username'] = user['username']
        session['email'] = user['email']
        session['role'] = user.get('role', 'customer')
        
        flash('Login successful!')
        return redirect(url_for('home'))
        
    except Exception as e:
        print(f"Error during login: {e}")
        flash('Login failed')
        return render_template('login.html')

@app.route('/logout')
def logout():
    """User logout"""
    session.clear()
    flash('Logged out successfully')
    return redirect(url_for('index'))

@app.route('/home')
@login_required
def home():
    """Dashboard/Home page for logged in users"""
    try:
        # Get all movies with showtimes
        movies = local_db.get_all_movies()
        
        # Add showtimes to each movie
        for movie in movies:
            movie['showtimes'] = local_db.get_showtimes_by_movie(movie['movie_id'])
        
        return render_template('home.html', movies=movies)
    except Exception as e:
        print(f"Error loading home page: {e}")
        flash('Error loading movies')
        return render_template('home.html', movies=[])

@app.route('/search')
@login_required
def search():
    """Search movies"""
    try:
        query = request.args.get('q', '')
        genre = request.args.get('genre', '')
        search_real = request.args.get('real', 'false').lower() == 'true'

        movies = []

        if query and search_real:
            # Search real movies from API
            print(f"🔍 Searching real movies for: {query}")
            real_movies = local_db.search_real_movies(query)
            movies.extend(real_movies)

        # Also search local database
        local_movies = local_db.search_movies(query=query, genre=genre)

        # Combine results and remove duplicates
        movie_ids = set()
        combined_movies = []

        for movie in movies + local_movies:
            movie_id = movie.get('movie_id') or movie.get('tmdb_id')
            if movie_id not in movie_ids:
                movie_ids.add(movie_id)
                combined_movies.append(movie)

        # Add showtimes to each movie
        for movie in combined_movies:
            if 'movie_id' in movie:
                movie['showtimes'] = local_db.get_showtimes_by_movie(movie['movie_id'])
            else:
                movie['showtimes'] = []

        return render_template('search_results.html',
                             movies=combined_movies,
                             query=query,
                             genre=genre,
                             search_real=search_real)
    except Exception as e:
        print(f"Error searching movies: {e}")
        flash('Error searching movies')
        return render_template('search_results.html', movies=[], query='', genre='', search_real=False)

@app.route('/booking/<movie_id>/<showtime_id>')
@login_required
def booking_form(movie_id, showtime_id):
    """Show booking form"""
    try:
        print(f"🎬 Booking form requested for movie_id: {movie_id}, showtime_id: {showtime_id}")

        movie = local_db.get_movie_by_id(movie_id)
        print(f"📽️ Movie found: {movie['title'] if movie else 'None'}")

        showtime = local_db.get_showtime_by_id(showtime_id)
        print(f"🕐 Showtime found: {showtime['show_date'] + ' ' + showtime['show_time'] if showtime else 'None'}")

        occupied_seats = local_db.get_occupied_seats(showtime_id)
        print(f"💺 Occupied seats: {occupied_seats}")

        if not movie or not showtime:
            print("❌ Movie or showtime not found")
            flash('Movie or showtime not found')
            return redirect(url_for('search'))

        print("✅ Rendering booking form")
        return render_template('booking_form.html',
                             movie=movie,
                             showtime=showtime,
                             occupied_seats=occupied_seats)
    except Exception as e:
        print(f"❌ Error loading booking form: {e}")
        import traceback
        traceback.print_exc()
        flash('Error loading booking form')
        return redirect(url_for('search'))

@app.route('/book', methods=['POST'])
@login_required
def book_tickets():
    """Process ticket booking - Create booking and redirect to payment"""
    try:
        movie_id = request.form.get('movie_id')
        showtime_id = request.form.get('showtime_id')
        selected_seats_json = request.form.get('selected_seats')
        customer_name = request.form.get('customer_name')
        customer_email = request.form.get('customer_email')
        customer_phone = request.form.get('customer_phone')
        total_amount = request.form.get('total_amount')

        if not all([movie_id, showtime_id, selected_seats_json, customer_name, customer_email, customer_phone]):
            flash('All fields are required')
            return redirect(url_for('booking_form', movie_id=movie_id, showtime_id=showtime_id))

        # Parse selected seats
        import json
        selected_seats = json.loads(selected_seats_json)

        # Get movie and showtime details
        movie = local_db.get_movie_by_id(movie_id)
        showtime = local_db.get_showtime_by_id(showtime_id)

        # Calculate amounts
        tickets_amount = sum(seat['price'] for seat in selected_seats)
        convenience_fee = round(tickets_amount * 0.02)  # 2% convenience fee
        final_amount = tickets_amount + convenience_fee

        # Create pending booking
        booking_data = {
            'user_id': session['user_id'],
            'movie_id': movie_id,
            'showtime_id': showtime_id,
            'movie_title': movie['title'],
            'show_date': showtime['show_date'],
            'show_time': showtime['show_time'],
            'theater_name': showtime['theater_name'],
            'screen_number': showtime['screen_number'],
            'selected_seats': selected_seats,
            'seats': [seat['id'] for seat in selected_seats],  # For compatibility
            'tickets_amount': tickets_amount,
            'convenience_fee': convenience_fee,
            'total_amount': final_amount,
            'customer_name': customer_name,
            'customer_email': customer_email,
            'customer_phone': customer_phone,
            'booking_status': 'pending_payment'
        }

        booking = local_db.create_booking(booking_data)

        # Store booking data in session for payment page
        session['pending_booking'] = booking

        return redirect(url_for('payment_page', booking_id=booking['booking_id']))

    except Exception as e:
        print(f"Error processing booking: {e}")
        import traceback
        traceback.print_exc()
        flash('Booking failed')
        return redirect(url_for('search'))

@app.route('/payment/<booking_id>')
@login_required
def payment_page(booking_id):
    """Show payment page"""
    try:
        booking = local_db.get_booking_by_id(booking_id)
        if not booking or booking['user_id'] != session['user_id']:
            flash('Booking not found')
            return redirect(url_for('my_bookings'))

        if booking['booking_status'] != 'pending_payment':
            flash('Payment already completed or booking cancelled')
            return redirect(url_for('ticket', booking_id=booking_id))

        return render_template('payment.html',
                             booking_data=booking,
                             razorpay_key_id=RAZORPAY_KEY_ID)
    except Exception as e:
        print(f"Error loading payment page: {e}")
        flash('Error loading payment page')
        return redirect(url_for('my_bookings'))

@app.route('/payment/verify', methods=['POST'])
@login_required
def verify_payment():
    """Verify payment and confirm booking"""
    try:
        import json
        data = request.get_json()

        booking_id = data.get('booking_id')
        payment_id = data.get('razorpay_payment_id')
        order_id = data.get('razorpay_order_id')
        signature = data.get('razorpay_signature')

        # Get booking
        booking = local_db.get_booking_by_id(booking_id)
        if not booking or booking['user_id'] != session['user_id']:
            return jsonify({'success': False, 'error': 'Invalid booking'})

        # In a real app, verify the payment signature with Razorpay
        # For demo purposes, we'll assume payment is successful

        # Update booking status
        booking['booking_status'] = 'confirmed'
        booking['payment_id'] = payment_id
        booking['payment_status'] = 'completed'
        booking['confirmed_at'] = datetime.now().isoformat()

        # Update in database
        local_db.DATABASE['bookings'][booking_id] = booking
        local_db.save_database()

        # Send SMS confirmation
        try:
            print(f"📱 Sending booking confirmation SMS to {booking['customer_phone']}")
            sms_success, sms_result = sms_service.send_booking_confirmation_sms(booking)
            if sms_success:
                print(f"✅ SMS sent successfully: {sms_result}")
                booking['sms_sent'] = True
                booking['sms_id'] = sms_result
            else:
                print(f"❌ SMS failed: {sms_result}")
                booking['sms_sent'] = False
                booking['sms_error'] = sms_result

            # Update booking with SMS status
            local_db.DATABASE['bookings'][booking_id] = booking
            local_db.save_database()

        except Exception as e:
            print(f"❌ Error sending SMS: {e}")

        return jsonify({'success': True, 'booking_id': booking_id})

    except Exception as e:
        print(f"Error verifying payment: {e}")
        return jsonify({'success': False, 'error': 'Payment verification failed'})

@app.route('/booking/success/<booking_id>')
@login_required
def booking_success(booking_id):
    """Show booking success page"""
    try:
        booking = local_db.get_booking_by_id(booking_id)
        if not booking or booking['user_id'] != session['user_id']:
            flash('Booking not found')
            return redirect(url_for('my_bookings'))

        return render_template('booking_success.html', booking=booking)
    except Exception as e:
        print(f"Error loading success page: {e}")
        flash('Error loading success page')
        return redirect(url_for('my_bookings'))

@app.route('/ticket/<booking_id>')
@login_required
def ticket(booking_id):
    """Show ticket"""
    try:
        booking = local_db.get_booking_by_id(booking_id)
        if not booking:
            flash('Booking not found')
            return redirect(url_for('my_bookings'))
        
        return render_template('ticket.html', booking=booking)
    except Exception as e:
        print(f"Error loading ticket: {e}")
        flash('Error loading ticket')
        return redirect(url_for('my_bookings'))

@app.route('/my-bookings')
@login_required
def my_bookings():
    """Show user's bookings"""
    try:
        bookings = local_db.get_bookings_by_user(session['user_id'])
        return render_template('my_bookings.html', bookings=bookings)
    except Exception as e:
        print(f"Error loading bookings: {e}")
        flash('Error loading bookings')
        return render_template('my_bookings.html', bookings=[])

@app.route('/feedback', methods=['GET', 'POST'])
@login_required
def feedback():
    """Feedback page and submission"""
    if request.method == 'GET':
        return render_template('feedback.html')

    # Handle POST request - feedback submission
    try:
        feedback_type = request.form.get('feedback_type')
        subject = request.form.get('subject')
        message = request.form.get('message')
        rating = request.form.get('rating')

        if not all([feedback_type, subject, message]):
            flash('All fields are required')
            return render_template('feedback.html')

        # Create feedback data
        feedback_data = {
            'user_id': session['user_id'],
            'username': session['username'],
            'email': session['email'],
            'feedback_type': feedback_type,
            'subject': subject,
            'message': message,
            'rating': int(rating) if rating else None,
            'status': 'submitted',
            'created_at': datetime.now().isoformat()
        }

        # Save feedback to database
        feedback_record = local_db.create_feedback(feedback_data)

        flash('Thank you for your feedback! We appreciate your input and will review it soon.')
        return redirect(url_for('feedback_success'))

    except Exception as e:
        print(f"Error submitting feedback: {e}")
        flash('Error submitting feedback. Please try again.')
        return render_template('feedback.html')

@app.route('/feedback/success')
@login_required
def feedback_success():
    """Feedback submission success page"""
    return render_template('feedback_success.html')

@app.route('/admin/refresh-movies')
@login_required
def refresh_movies():
    """Refresh movie data from API (admin function)"""
    try:
        # Check if user is admin (you can add proper admin check here)
        if session.get('role') != 'admin':
            flash('Admin access required')
            return redirect(url_for('home'))

        success = local_db.refresh_movie_data()
        if success:
            flash('Movie data refreshed successfully from TMDB API!')
        else:
            flash('Failed to refresh movie data')

        return redirect(url_for('home'))
    except Exception as e:
        print(f"Error refreshing movies: {e}")
        flash('Error refreshing movie data')
        return redirect(url_for('home'))

@app.route('/api/movies/refresh', methods=['POST'])
@login_required
def api_refresh_movies():
    """API endpoint to refresh movies"""
    try:
        success = local_db.refresh_movie_data()
        return jsonify({'success': success})
    except Exception as e:
        print(f"Error in API refresh: {e}")
        return jsonify({'success': False, 'error': str(e)})

@app.route('/test-images')
def test_images():
    """Test page for movie images"""
    return render_template('test_images.html')

@app.route('/force-load-movies')
@login_required
def force_load_movies():
    """Force load enhanced movies with images"""
    try:
        # Clear existing data
        local_db.DATABASE['movies'].clear()
        local_db.DATABASE['showtimes'].clear()

        # Load enhanced movies
        enhanced_movies = local_db.get_fallback_movies()

        for movie_data in enhanced_movies:
            movie = local_db.create_movie(movie_data)
            local_db.generate_showtimes_for_movie(movie)

        flash(f'Successfully loaded {len(enhanced_movies)} movies with images!')
        return redirect(url_for('home'))

    except Exception as e:
        print(f"Error force loading movies: {e}")
        flash('Error loading enhanced movies')
        return redirect(url_for('home'))

if __name__ == '__main__':
    print("🎬 Starting MovieMagic with Local Database...")
    print("📊 Sample data initialized")
    print("🚀 Server running at http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)
