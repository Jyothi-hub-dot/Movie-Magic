# 🎬 MovieMagic Professional Setup Guide

## 🚀 **Complete BookMyShow-like System**

### ✅ **Professional Features Included:**
- **Advanced Seat Selection** with VIP/Premium/Regular categories
- **Real Payment Integration** (Razorpay for India)
- **SMS Notifications** to mobile phones (Twilio)
- **Professional UI** with animations and effects
- **Booking Management** with cancellation and refunds
- **QR Code Tickets** for theater entry
- **Real-time seat availability**
- **Multiple payment methods**

---

## 📋 **Prerequisites**

1. **Python 3.8+** installed
2. **Twilio Account** (for SMS) - [Sign up here](https://www.twilio.com/try-twilio)
3. **Razorpay Account** (for payments) - [Sign up here](https://razorpay.com/)
4. **Mobile phone** for testing SMS notifications

---

## 🛠️ **Quick Installation**

### **Step 1: Install Dependencies**
```bash
pip install flask twilio razorpay python-dotenv requests
```

### **Step 2: Configure Services**

Create a `.env` file with your credentials:
```env
# SMS Configuration (Twilio)
ENABLE_SMS=True
SMS_PROVIDER=twilio
TWILIO_ACCOUNT_SID=your_twilio_account_sid
TWILIO_AUTH_TOKEN=your_twilio_auth_token
TWILIO_PHONE_NUMBER=+1234567890

# Payment Configuration (Razorpay)
RAZORPAY_KEY_ID=rzp_test_your_key_here
RAZORPAY_KEY_SECRET=your_razorpay_secret

# Flask Configuration
SECRET_KEY=your_secret_key_here
```

### **Step 3: Start the Application**
```bash
python app_simple.py
```

### **Step 4: Access the System**
Open: `http://localhost:5000`

---

## 📱 **SMS Setup (Twilio)**

### **Get Free Twilio Account:**
1. Go to [Twilio](https://www.twilio.com/try-twilio)
2. Sign up for free trial ($15 credit)
3. Get your credentials from the dashboard:
   - **Account SID**
   - **Auth Token**
   - **Phone Number** (free with trial)

### **Add to .env file:**
```env
TWILIO_ACCOUNT_SID=ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
TWILIO_AUTH_TOKEN=your_auth_token_here
TWILIO_PHONE_NUMBER=+1234567890
```

### **Test SMS:**
```bash
python sms_service.py
```

---

## 💳 **Payment Setup (Razorpay)**

### **Get Free Razorpay Account:**
1. Go to [Razorpay](https://razorpay.com/)
2. Sign up for free account
3. Go to Settings → API Keys
4. Generate **Test Keys** (free for testing)

### **Add to .env file:**
```env
RAZORPAY_KEY_ID=rzp_test_xxxxxxxxxxxxxxxx
RAZORPAY_KEY_SECRET=your_secret_key_here
```

### **Test Payment:**
- Use test card: `4111 1111 1111 1111`
- Any future expiry date
- Any CVV (e.g., 123)

---

## 🎯 **Complete User Journey**

### **1. User Registration**
- Go to `/register`
- Create account with email/password

### **2. Browse Movies**
- Login and go to `/home`
- 3 sample movies available:
  - Avengers: Endgame
  - The Dark Knight
  - Inception

### **3. Professional Seat Selection**
- Click "Book Now" on any movie
- Visual seat map with categories:
  - **VIP (A-B):** ₹300 - Premium front rows
  - **Premium (C-F):** ₹200 - Best viewing
  - **Regular (G-L):** ₹150 - Standard seats
- Real-time seat availability
- Multiple seat selection (up to 10)

### **4. Customer Details**
- Fill name, email, mobile number
- Age group selection
- Terms & conditions

### **5. Payment Process**
- Professional payment page
- Multiple payment methods:
  - Credit/Debit Cards
  - UPI (PhonePe, GPay, Paytm)
  - Net Banking
  - Digital Wallets
- Secure Razorpay integration
- Real-time payment verification

### **6. Instant Confirmation**
- SMS sent to mobile immediately
- Digital ticket with QR code
- Booking confirmation page
- Email receipt (optional)

### **7. Booking Management**
- View all bookings at `/my-bookings`
- Print tickets
- Share booking details
- QR codes for theater entry

---

## 🔧 **Advanced Features**

### **Real-time Features:**
- Live seat availability updates
- Instant payment confirmation
- Immediate SMS delivery
- Dynamic pricing by seat category

### **Professional UI:**
- Smooth animations and transitions
- Responsive design for all devices
- BookMyShow-inspired interface
- Professional color schemes and typography

### **Security Features:**
- Secure payment processing
- Encrypted customer data
- Session management
- Input validation and sanitization

### **Mobile Integration:**
- SMS notifications with booking details
- QR codes for easy theater entry
- Mobile-responsive design
- Share functionality

---

## 🧪 **Testing Guide**

### **Complete Test Flow:**
1. **Register:** `test@example.com` / `password123`
2. **Login** and browse movies
3. **Select Movie:** Choose "Avengers: Endgame"
4. **Pick Showtime:** Any available time
5. **Select Seats:** Choose 2-3 seats from different categories
6. **Customer Details:** Use your real mobile number
7. **Payment:** Use test card `4111 1111 1111 1111`
8. **Confirmation:** Check SMS on your phone
9. **View Ticket:** Digital ticket with QR code

### **Test Individual Services:**
```bash
# Test SMS service
python sms_service.py

# Test database
python test_db.py

# Test Flask app
python app_simple.py
```

---

## 🚀 **Production Ready**

### **For Live Deployment:**
1. **Switch to Live Keys:**
   - Razorpay: Get live API keys
   - Twilio: Upgrade for unlimited SMS

2. **Security Enhancements:**
   - Use strong `SECRET_KEY`
   - Enable HTTPS
   - Set up proper database (PostgreSQL)
   - Add rate limiting

3. **Scaling Options:**
   - Redis for caching
   - Background tasks with Celery
   - Load balancing with Nginx
   - Docker containerization

---

## 📞 **Support & Troubleshooting**

### **Common Issues:**

**SMS Not Working:**
- Check Twilio credentials
- Verify phone number format (+91xxxxxxxxxx)
- Check Twilio account balance

**Payment Failing:**
- Verify Razorpay test keys
- Use correct test card numbers
- Check browser console for errors

**Seats Not Updating:**
- Clear browser cache
- Check JavaScript console
- Refresh the page

### **Debug Mode:**
- Check console output for detailed error messages
- Enable Flask debug mode
- Test services individually

---

## 🎉 **You're All Set!**

Your professional movie booking system now includes:

✅ **Real payment processing** with Razorpay
✅ **SMS notifications** to customer phones
✅ **Professional seat selection** with categories
✅ **Complete booking management**
✅ **BookMyShow-like user experience**
✅ **Mobile-responsive design**
✅ **QR code tickets**
✅ **Secure data handling**

**Start booking movies and enjoy the professional cinema experience!** 🍿🎬

---

## 📧 **Need Help?**

If you encounter any issues:
1. Check the console output for error messages
2. Verify all environment variables are set
3. Test individual services (SMS, Payment) separately
4. Ensure all dependencies are installed

**Happy movie booking!** 🎭🎪
