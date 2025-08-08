# 🎬 MovieMagic Setup Guide

Welcome to MovieMagic - Your Ultimate Cinema Booking Experience!

## 📋 Prerequisites

Before setting up MovieMagic, ensure you have:

1. **Python 3.8+** installed
2. **AWS Account** with DynamoDB access
3. **AWS CLI** configured or AWS credentials set up
4. **Git** (if cloning from repository)

## 🚀 Quick Setup

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

If `requirements.txt` doesn't exist, install these packages:

```bash
pip install flask boto3 python-dotenv werkzeug textblob
```

### Step 2: Configure AWS Credentials

Choose one of these methods:

**Option A: AWS CLI (Recommended)**
```bash
aws configure
```

**Option B: Environment Variables**
```bash
export AWS_ACCESS_KEY_ID=your_access_key
export AWS_SECRET_ACCESS_KEY=your_secret_key
export AWS_DEFAULT_REGION=ap-south-1
```

**Option C: IAM Roles (for EC2/Lambda)**
- Attach appropriate IAM role with DynamoDB permissions

### Step 3: Set Up DynamoDB Tables

Run the table setup script:

```bash
python setup_dynamodb_tables.py
```

This will create all required tables:
- `MovieMagic_users`
- `MovieMagic_movies`
- `MovieMagic_bookings`
- `MovieMagic_showtimes`
- `MovieMagic_reviews`
- `MovieMagic_feedback`

### Step 4: Insert Sample Data

Populate the database with sample movies and test users:

```bash
python insert_sample_data.py
```

### Step 5: Configure Environment

The `.env` file is already configured for basic testing. For production or email features, update:

```bash
# Enable email notifications
ENABLE_EMAIL=True
SENDER_EMAIL=your-email@gmail.com
SENDER_PASSWORD=your-app-password
```

### Step 6: Run the Application

```bash
python app.py
```

The application will be available at: `http://localhost:5000`

## 🧪 Testing the Application

### Test Accounts

Use these pre-created accounts for testing:

**Customer Account:**
- Email: `customer@moviemagic.com`
- Password: `customer123`

**Admin Account:**
- Email: `admin@moviemagic.com`
- Password: `admin123`

**Additional Test Users:**
- Email: `john.doe@example.com` / Password: `password123`
- Email: `jane.smith@example.com` / Password: `password123`

### Testing Flow

1. **Registration & Login**
   - Visit `http://localhost:5000`
   - Try registering a new account
   - Login with test credentials

2. **Browse Movies**
   - Navigate to Home page
   - Use the Search functionality
   - Filter by genre

3. **Book Tickets**
   - Select a movie and showtime
   - Choose seats (interactive seat map)
   - Fill customer details
   - Complete booking

4. **View Tickets**
   - Check "My Bookings" page
   - View digital ticket
   - Test print functionality

5. **Admin Features**
   - Login as admin
   - Add new movies
   - View booking analytics

## 🎯 Key Features to Test

### ✅ User Management
- [x] User registration with validation
- [x] Secure login/logout
- [x] Role-based access (customer/admin)
- [x] Session management

### ✅ Movie Management
- [x] Browse movie catalog
- [x] Search and filter movies
- [x] View movie details and showtimes
- [x] Admin movie management

### ✅ Booking System
- [x] Interactive seat selection (8x10 grid)
- [x] Real-time seat availability
- [x] Multiple seat booking (max 6)
- [x] Booking confirmation
- [x] Digital ticket generation

### ✅ User Experience
- [x] Responsive design
- [x] Cinema-themed UI
- [x] Smooth animations
- [x] Mobile-friendly interface

### ✅ Data Management
- [x] DynamoDB integration
- [x] Proper indexing for queries
- [x] Data validation
- [x] Error handling

## 📧 Email Configuration (Optional)

To enable booking confirmation emails:

1. **For Gmail:**
   ```bash
   ENABLE_EMAIL=True
   SMTP_SERVER=smtp.gmail.com
   SMTP_PORT=587
   SENDER_EMAIL=your-gmail@gmail.com
   SENDER_PASSWORD=your-app-password
   ```

2. **Generate App Password:**
   - Enable 2FA on Gmail
   - Go to Google Account settings
   - Generate App Password for "Mail"
   - Use this password in `.env`

3. **For Other Providers:**
   - Outlook: `smtp-mail.outlook.com:587`
   - Yahoo: `smtp.mail.yahoo.com:587`

## 🔧 Troubleshooting

### Common Issues

**1. DynamoDB Access Denied**
```
Solution: Check AWS credentials and IAM permissions
Required permissions: dynamodb:CreateTable, dynamodb:PutItem, dynamodb:GetItem, dynamodb:Query, dynamodb:Scan
```

**2. Tables Already Exist**
```
This is normal - the script will skip existing tables
```

**3. Email Not Sending**
```
Check SMTP settings and app password
Verify ENABLE_EMAIL=True in .env
```

**4. Seat Selection Not Working**
```
Check browser console for JavaScript errors
Ensure templates are properly loaded
```

**5. Movies Not Showing**
```
Run: python insert_sample_data.py
Check DynamoDB tables have data
```

## 🎨 Customization

### Modify Cinema Details
Update in `.env`:
```bash
CINEMA_NAME=Your Cinema Name
CINEMA_ADDRESS=Your Address
CINEMA_PHONE=Your Phone
```

### Change Ticket Pricing
```bash
DEFAULT_TICKET_PRICE=200  # Change from 150 to 200
```

### Modify Seat Layout
In `templates/booking_form.html`, adjust:
```javascript
// Change from 8x10 to 10x12
{% for row in range(10) %}  // Instead of range(8)
    {% for seat in range(12) %}  // Instead of range(10)
```

### Add New Movie Genres
In `templates/search_results.html`, add options:
```html
<option value="horror">Horror</option>
<option value="documentary">Documentary</option>
```

## 📊 Database Schema

### Users Table
- Primary Key: `email`
- GSI: `user_id`
- Attributes: username, password, role, phone, created_at

### Movies Table
- Primary Key: `movie_id`
- GSI: `genre`
- Attributes: title, director, description, duration, rating

### Bookings Table
- Primary Key: `booking_id`
- GSI: `user_id`, `showtime_id`
- Attributes: seats, total_amount, booking_status

### Showtimes Table
- Primary Key: `showtime_id`
- GSI: `movie_id` + `show_date`
- Attributes: show_time, theater_name, ticket_price

## 🚀 Production Deployment

### Environment Variables
```bash
FLASK_ENV=production
FLASK_DEBUG=False
SECRET_KEY=generate-strong-secret-key
ENABLE_EMAIL=True
```

### Security Considerations
- Use strong secret keys
- Enable HTTPS
- Set up proper IAM roles
- Monitor DynamoDB usage
- Implement rate limiting

### Performance Optimization
- Use DynamoDB auto-scaling
- Implement caching
- Optimize queries
- Monitor application metrics

## 📞 Support

If you encounter issues:

1. Check the troubleshooting section
2. Verify AWS credentials and permissions
3. Ensure all dependencies are installed
4. Check application logs for errors

## 🎉 Success!

If everything is working correctly, you should see:
- Beautiful cinema-themed interface
- Functional movie browsing and booking
- Interactive seat selection
- Digital ticket generation
- Email confirmations (if configured)

Enjoy your MovieMagic cinema booking system! 🍿🎬
