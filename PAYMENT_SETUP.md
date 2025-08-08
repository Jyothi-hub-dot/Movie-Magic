# 💳 Payment Setup Guide - MovieMagic

## 🎯 **Current Status: Demo Mode**

Your MovieMagic system is currently running in **Demo Mode** - no real money will be charged. This allows you to test the complete booking flow without setting up payment accounts.

---

## 🧪 **Demo Mode (Current)**

### **How it Works:**
- Select any payment method
- Click "Pay" button
- System simulates successful payment after 2 seconds
- Booking gets confirmed automatically
- SMS notifications work (if configured)

### **Perfect for Testing:**
- Complete booking flow
- Seat selection
- Customer details
- Payment interface
- Booking confirmation
- SMS notifications

---

## 🚀 **Enable Real Payments (Optional)**

If you want to process **real money transactions**, follow these steps:

### **Step 1: Get Razorpay Account (Free)**
1. Go to [Razorpay.com](https://razorpay.com/)
2. Sign up for free account
3. Complete KYC verification
4. Get your API keys

### **Step 2: Get Test Keys**
1. Login to Razorpay Dashboard
2. Go to **Settings** → **API Keys**
3. Generate **Test Keys** (free for testing)
4. Copy your:
   - **Key ID** (starts with `rzp_test_`)
   - **Key Secret**

### **Step 3: Configure Environment**
Create a `.env` file in your project folder:

```env
# Payment Configuration
RAZORPAY_KEY_ID=rzp_test_your_actual_key_here
RAZORPAY_KEY_SECRET=your_actual_secret_here

# SMS Configuration (optional)
ENABLE_SMS=True
TWILIO_ACCOUNT_SID=your_twilio_sid
TWILIO_AUTH_TOKEN=your_twilio_token
TWILIO_PHONE_NUMBER=+1234567890
```

### **Step 4: Restart Application**
```bash
python app_simple.py
```

### **Step 5: Test Real Payments**
Use Razorpay test cards:
- **Card:** `4111 1111 1111 1111`
- **Expiry:** Any future date
- **CVV:** Any 3 digits
- **OTP:** `123456`

---

## 📱 **SMS Setup (Optional)**

### **Get Free Twilio Account:**
1. Go to [Twilio.com](https://www.twilio.com/try-twilio)
2. Sign up for free trial ($15 credit)
3. Get phone number and credentials
4. Add to `.env` file (see above)

### **SMS Features:**
- Instant booking confirmation
- Ticket details to customer phone
- Professional SMS templates
- Booking reminders (can be scheduled)

---

## 🎮 **How to Test Everything**

### **Complete Test Flow:**
1. **Register:** Create account at `/register`
2. **Login:** Sign in to your account
3. **Browse:** Go to `/home` to see movies
4. **Select:** Click "Book Now" on any movie
5. **Choose Seats:** Select from VIP/Premium/Regular
6. **Customer Details:** Fill with your real mobile number
7. **Payment:** Select any payment method and pay
8. **Confirmation:** Get instant confirmation
9. **SMS:** Check your phone for booking SMS
10. **Ticket:** View digital ticket with QR code

### **Test Different Scenarios:**
- Book different seat categories
- Try multiple seats
- Test with different customer details
- Check booking history at `/my-bookings`

---

## 🔧 **Troubleshooting**

### **Payment Issues:**
- **Demo Mode:** Should work automatically
- **Real Mode:** Check Razorpay keys in `.env`
- **Browser:** Clear cache and try again

### **SMS Issues:**
- Check Twilio credentials
- Verify phone number format
- Check Twilio account balance

### **General Issues:**
- Restart Flask app: `python app_simple.py`
- Check console for error messages
- Verify all dependencies installed

---

## 🎉 **You're All Set!**

Your MovieMagic system now supports:

✅ **Demo payments** (current) - Perfect for testing
✅ **Real payments** (when configured) - Process actual money
✅ **SMS notifications** (when configured) - Send to customer phones
✅ **Professional booking flow** - Complete cinema experience
✅ **Multiple payment methods** - Cards, UPI, Net Banking, Wallets

**Start testing the complete booking experience!** 🎬🍿

---

## 📞 **Need Help?**

- **Demo Mode:** Just click any payment method and proceed
- **Real Payments:** Follow the Razorpay setup steps above
- **SMS:** Follow the Twilio setup steps above
- **Issues:** Check the troubleshooting section

**Happy movie booking!** 🎭🎪
