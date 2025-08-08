#!/usr/bin/env python3
"""
SMS Service for MovieMagic
Supports Twilio and AWS SNS for sending SMS notifications
"""

import os
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

# SMS Configuration
SMS_PROVIDER = os.environ.get('SMS_PROVIDER', 'twilio')  # 'twilio' or 'aws_sns'
ENABLE_SMS = os.environ.get('ENABLE_SMS', 'True').lower() == 'true'

# Twilio Configuration
TWILIO_ACCOUNT_SID = os.environ.get('TWILIO_ACCOUNT_SID')
TWILIO_AUTH_TOKEN = os.environ.get('TWILIO_AUTH_TOKEN')
TWILIO_PHONE_NUMBER = os.environ.get('TWILIO_PHONE_NUMBER')

# AWS SNS Configuration
AWS_REGION = os.environ.get('AWS_REGION', 'ap-south-1')
AWS_ACCESS_KEY_ID = os.environ.get('AWS_ACCESS_KEY_ID')
AWS_SECRET_ACCESS_KEY = os.environ.get('AWS_SECRET_ACCESS_KEY')

def send_sms_twilio(phone_number, message):
    """Send SMS using Twilio"""
    try:
        from twilio.rest import Client
        
        client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
        
        # Format phone number (add +91 for India if not present)
        if not phone_number.startswith('+'):
            phone_number = '+91' + phone_number
        
        message = client.messages.create(
            body=message,
            from_=TWILIO_PHONE_NUMBER,
            to=phone_number
        )
        
        print(f"✅ SMS sent via Twilio: {message.sid}")
        return True, message.sid
        
    except Exception as e:
        print(f"❌ Twilio SMS failed: {e}")
        return False, str(e)

def send_sms_aws_sns(phone_number, message):
    """Send SMS using AWS SNS"""
    try:
        import boto3
        
        sns = boto3.client(
            'sns',
            region_name=AWS_REGION,
            aws_access_key_id=AWS_ACCESS_KEY_ID,
            aws_secret_access_key=AWS_SECRET_ACCESS_KEY
        )
        
        # Format phone number (add +91 for India if not present)
        if not phone_number.startswith('+'):
            phone_number = '+91' + phone_number
        
        response = sns.publish(
            PhoneNumber=phone_number,
            Message=message,
            MessageAttributes={
                'AWS.SNS.SMS.SenderID': {
                    'DataType': 'String',
                    'StringValue': 'MovieMagic'
                },
                'AWS.SNS.SMS.SMSType': {
                    'DataType': 'String',
                    'StringValue': 'Transactional'
                }
            }
        )
        
        print(f"✅ SMS sent via AWS SNS: {response['MessageId']}")
        return True, response['MessageId']
        
    except Exception as e:
        print(f"❌ AWS SNS SMS failed: {e}")
        return False, str(e)

def send_sms(phone_number, message):
    """Send SMS using configured provider"""
    if not ENABLE_SMS:
        print("📱 SMS disabled in configuration")
        return True, "SMS_DISABLED"
    
    if not phone_number or not message:
        print("❌ Missing phone number or message")
        return False, "MISSING_DATA"
    
    # Clean phone number (remove spaces, dashes, etc.)
    phone_number = ''.join(filter(str.isdigit, phone_number))
    
    # Validate Indian phone number (10 digits)
    if len(phone_number) != 10:
        print(f"❌ Invalid phone number format: {phone_number}")
        return False, "INVALID_PHONE"
    
    print(f"📱 Sending SMS to {phone_number} via {SMS_PROVIDER}")
    
    if SMS_PROVIDER == 'twilio':
        return send_sms_twilio(phone_number, message)
    elif SMS_PROVIDER == 'aws_sns':
        return send_sms_aws_sns(phone_number, message)
    else:
        print(f"❌ Unknown SMS provider: {SMS_PROVIDER}")
        return False, "UNKNOWN_PROVIDER"

def send_booking_confirmation_sms(booking_data):
    """Send booking confirmation SMS"""
    try:
        phone = booking_data.get('customer_phone')
        movie_title = booking_data.get('movie_title')
        show_date = booking_data.get('show_date')
        show_time = booking_data.get('show_time')
        seats = booking_data.get('seats', [])
        booking_id = booking_data.get('booking_id', '')[:8]
        theater = booking_data.get('theater_name', 'MovieMagic Cinema')
        total_amount = booking_data.get('total_amount')
        
        # Create SMS message
        seats_text = ', '.join(seats) if isinstance(seats, list) else str(seats)
        
        message = f"""🎬 MovieMagic Booking Confirmed!

Movie: {movie_title}
Date: {show_date}
Time: {show_time}
Theater: {theater}
Seats: {seats_text}
Amount: ₹{total_amount}
Booking ID: {booking_id}

Show this SMS at the theater entrance.
Arrive 15 mins early. Enjoy the show! 🍿

- MovieMagic Team"""
        
        return send_sms(phone, message)
        
    except Exception as e:
        print(f"❌ Error sending booking confirmation SMS: {e}")
        return False, str(e)

def send_booking_reminder_sms(booking_data):
    """Send booking reminder SMS (1 hour before show)"""
    try:
        phone = booking_data.get('customer_phone')
        movie_title = booking_data.get('movie_title')
        show_time = booking_data.get('show_time')
        theater = booking_data.get('theater_name', 'MovieMagic Cinema')
        seats = booking_data.get('seats', [])
        
        seats_text = ', '.join(seats) if isinstance(seats, list) else str(seats)
        
        message = f"""🔔 MovieMagic Reminder!

Your show "{movie_title}" starts in 1 hour!

Time: {show_time}
Theater: {theater}
Seats: {seats_text}

Please arrive 15 minutes early.
Have a great time! 🎬

- MovieMagic Team"""
        
        return send_sms(phone, message)
        
    except Exception as e:
        print(f"❌ Error sending reminder SMS: {e}")
        return False, str(e)

def send_cancellation_sms(booking_data):
    """Send booking cancellation SMS"""
    try:
        phone = booking_data.get('customer_phone')
        movie_title = booking_data.get('movie_title')
        booking_id = booking_data.get('booking_id', '')[:8]
        refund_amount = booking_data.get('refund_amount', booking_data.get('total_amount'))
        
        message = f"""❌ MovieMagic Booking Cancelled

Movie: {movie_title}
Booking ID: {booking_id}
Refund: ₹{refund_amount}

Your refund will be processed within 5-7 business days.

For support, contact us at support@moviemagic.com

- MovieMagic Team"""
        
        return send_sms(phone, message)
        
    except Exception as e:
        print(f"❌ Error sending cancellation SMS: {e}")
        return False, str(e)

def test_sms_service():
    """Test SMS service with a sample message"""
    test_phone = "9999999999"  # Replace with your test number
    test_message = "🎬 MovieMagic SMS Test - Service is working! 🍿"
    
    print("🧪 Testing SMS Service...")
    success, result = send_sms(test_phone, test_message)
    
    if success:
        print(f"✅ SMS test successful: {result}")
    else:
        print(f"❌ SMS test failed: {result}")
    
    return success

if __name__ == "__main__":
    # Test the SMS service
    test_sms_service()
    
    # Test booking confirmation SMS
    sample_booking = {
        'customer_phone': '9999999999',  # Replace with your test number
        'movie_title': 'Avengers: Endgame',
        'show_date': '2024-01-15',
        'show_time': '19:30',
        'theater_name': 'MovieMagic Cinema Hall',
        'seats': ['A1', 'A2'],
        'total_amount': 300,
        'booking_id': 'test123456789'
    }
    
    print("\n🧪 Testing booking confirmation SMS...")
    success, result = send_booking_confirmation_sms(sample_booking)
    
    if success:
        print(f"✅ Booking SMS test successful: {result}")
    else:
        print(f"❌ Booking SMS test failed: {result}")
