# 🎬 MovieMagic - Professional Movie Booking System

A complete **BookMyShow-like movie booking platform** with real movie data, payment integration, SMS notifications, and professional UI.

![MovieMagic](https://img.shields.io/badge/MovieMagic-v1.0-blue.svg)
![Python](https://img.shields.io/badge/Python-3.8+-green.svg)
![Flask](https://img.shields.io/badge/Flask-2.0+-red.svg)
![AWS](https://img.shields.io/badge/AWS-DynamoDB-orange.svg)

## ✨ **Features**

### 🎭 **Core Features**
- **Professional Movie Booking** - Complete end-to-end booking system
- **Real Movie Data** - Integration with TMDB API for current movies
- **Advanced Seat Selection** - VIP/Premium/Regular categories with visual seat map
- **Payment Integration** - Razorpay payment gateway with multiple payment methods
- **SMS Notifications** - Twilio integration for booking confirmations
- **User Management** - Registration, login, profile management
- **Booking Management** - View, cancel, and manage bookings

### 🎨 **Visual Experience**
- **Movie Posters & Backdrops** - High-quality images from TMDB
- **Professional UI** - BookMyShow-inspired design
- **Responsive Design** - Works on desktop, tablet, and mobile
- **Real Ratings** - Star ratings and user reviews
- **Smooth Animations** - Professional hover effects and transitions

### 🏗️ **Technical Features**
- **Dual Backend Support** - Local database + AWS DynamoDB
- **Real-time Updates** - Dynamic movie and showtime management
- **Error Handling** - Graceful fallback systems
- **Security** - Secure authentication and data protection
- **Scalable Architecture** - Ready for production deployment

## 🚀 **Quick Start**

### **1. Clone Repository**
```bash
git clone https://github.com/RAMATHULASIA/MovieMagic.git
cd MovieMagic
```

### **2. Install Dependencies**
```bash
pip install -r requirements.txt
```

### **3. Run Application**
```bash
python app_simple.py
```

### **4. Access Application**
Open your browser and go to: `http://localhost:5000`

## 🛠️ **Setup & Configuration**

### **Environment Variables**
Create a `.env` file with your configuration:

```env
# Basic Configuration
SECRET_KEY=your_secret_key_here

# Movie Database API (Optional)
TMDB_API_KEY=your_tmdb_api_key

# Payment Gateway (Optional)
RAZORPAY_KEY_ID=rzp_test_your_key
RAZORPAY_KEY_SECRET=your_secret

# SMS Service (Optional)
ENABLE_SMS=True
TWILIO_ACCOUNT_SID=your_twilio_sid
TWILIO_AUTH_TOKEN=your_twilio_token
TWILIO_PHONE_NUMBER=+1234567890

# AWS Backend (Optional)
USE_AWS=False
AWS_REGION_NAME=ap-south-1
AWS_ACCESS_KEY_ID=your_aws_key
AWS_SECRET_ACCESS_KEY=your_aws_secret
```

### **Backend Options**

#### **Local Database (Default)**
- Perfect for development and testing
- No additional setup required
- All features work out of the box

#### **AWS DynamoDB (Production)**
- Scalable cloud database
- See `AWS_BACKEND_SETUP.md` for detailed setup
- Requires AWS account and table creation

## 📱 **API Integrations**

### **TMDB (The Movie Database)**
- **Real movie data** with posters and ratings
- **Current releases** and popular movies
- **Free API** with generous limits
- Setup guide: `REAL_MOVIES_SETUP.md`

### **Razorpay Payment Gateway**
- **Multiple payment methods** (Cards, UPI, Net Banking, Wallets)
- **Test mode** for development
- **Production ready** for real transactions
- Setup guide: `PAYMENT_SETUP.md`

### **Twilio SMS Service**
- **Instant booking confirmations**
- **Professional SMS templates**
- **Free trial** with $15 credit
- Setup guide: `PROFESSIONAL_SETUP.md`

## 🎯 **Usage**

### **User Journey**
1. **Register/Login** - Create account or sign in
2. **Browse Movies** - View current movies with posters and ratings
3. **Select Showtime** - Choose from multiple theaters and times
4. **Choose Seats** - Interactive seat selection with categories
5. **Enter Details** - Customer information and preferences
6. **Make Payment** - Secure payment processing
7. **Get Confirmation** - Instant SMS and email confirmation
8. **Manage Bookings** - View, print, or cancel tickets

### **Admin Features**
- **Movie Management** - Add, edit, and manage movies
- **Showtime Management** - Configure theaters and schedules
- **Booking Analytics** - View booking statistics and reports
- **User Management** - Manage user accounts and permissions

## 🏗️ **Architecture**

### **Backend Architecture**
```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Flask App     │ ←→ │ Database Layer  │ ←→ │ External APIs   │
│                 │    │                 │    │                 │
│ • Routes        │    │ • Local DB      │    │ • TMDB API      │
│ • Templates     │    │ • AWS DynamoDB  │    │ • Razorpay      │
│ • Static Files  │    │ • Abstraction   │    │ • Twilio SMS    │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

### **Database Schema**
- **Users** - User accounts and profiles
- **Movies** - Movie information and metadata
- **Showtimes** - Theater schedules and availability
- **Bookings** - Ticket reservations and payments
- **Reviews** - User ratings and feedback
- **Feedback** - System feedback and suggestions

## 📁 **Project Structure**

```
MovieMagic/
├── app_simple.py              # Main Flask application
├── app.py                     # AWS-enabled Flask application
├── local_db.py               # Local database management
├── movie_api_service.py      # TMDB API integration
├── sms_service.py            # SMS notification service
├── templates/                # HTML templates
│   ├── base.html
│   ├── home.html
│   ├── booking_form.html
│   ├── payment.html
│   └── ...
├── static/                   # CSS, JS, images
│   └── css/
│       └── movie-images.css
├── requirements.txt          # Python dependencies
├── .env.example             # Environment variables template
├── README.md                # This file
└── docs/                    # Documentation
    ├── AWS_BACKEND_SETUP.md
    ├── PAYMENT_SETUP.md
    ├── REAL_MOVIES_SETUP.md
    └── PROFESSIONAL_SETUP.md
```

## 🧪 **Testing**

### **Test Scripts**
```bash
# Test backend connection
python test_backend_connection.py

# Test movie API
python movie_api_service.py

# Test SMS service
python sms_service.py

# Force load enhanced movies
python force_load_movies.py
```

### **Test Pages**
- `/test-images` - Test movie image loading
- `/force-load-movies` - Reload movies with images

## 🚀 **Deployment**

### **Local Development**
```bash
python app_simple.py
```

### **Production Deployment**
- **AWS EC2** - Virtual server deployment
- **AWS Elastic Beanstalk** - Platform-as-a-Service
- **Docker** - Containerized deployment
- **Heroku** - Simple cloud deployment

See deployment guides in the `docs/` folder.

## 🤝 **Contributing**

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 **License**

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 **Acknowledgments**

- **TMDB** - Movie database and images
- **Razorpay** - Payment processing
- **Twilio** - SMS notifications
- **AWS** - Cloud infrastructure
- **Flask** - Web framework
- **Bootstrap** - UI components

## 📞 **Support**

For support and questions:
- **Issues** - Create an issue on GitHub
- **Documentation** - Check the `docs/` folder
- **Email** - Contact the maintainer

---

**Built with ❤️ for movie lovers everywhere!** 🎬🍿

**Star ⭐ this repository if you found it helpful!**
