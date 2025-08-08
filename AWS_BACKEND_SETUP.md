# 🚀 AWS Backend Setup Guide - MovieMagic

## 🎯 **Complete AWS DynamoDB Backend Integration**

Your MovieMagic system now supports **both local and AWS cloud backends**! This guide will help you set up the complete AWS infrastructure for production deployment.

---

## 📋 **Current Status**

### ✅ **What's Already Configured:**
- **Dual Backend Support** - Local database + AWS DynamoDB
- **Automatic Fallback** - Uses local DB if AWS is unavailable
- **AWS SDK Integration** - boto3 for DynamoDB and SNS
- **Environment-based Configuration** - Easy switching between local/cloud
- **Error Handling** - Graceful fallback on AWS connection issues

### 🔧 **Backend Options:**
1. **Local Database** (Current) - SQLite-like local storage
2. **AWS DynamoDB** (Production) - Scalable cloud database
3. **Hybrid Mode** - AWS with local fallback

---

## 🛠️ **AWS Setup Steps**

### **Step 1: Install AWS SDK**
```bash
pip install boto3
```

### **Step 2: Create AWS Account & Setup**
1. **Sign up** at [AWS Console](https://aws.amazon.com/)
2. **Get Free Tier** (12 months free)
3. **Create IAM User** with DynamoDB permissions
4. **Generate Access Keys**

### **Step 3: Configure AWS Credentials**

**Option A: Environment Variables (.env file)**
```env
# AWS Configuration
USE_AWS=True
AWS_REGION_NAME=ap-south-1
AWS_ACCESS_KEY_ID=your_access_key_here
AWS_SECRET_ACCESS_KEY=your_secret_key_here

# DynamoDB Table Names
USERS_TABLE_NAME=MovieMagic_users
MOVIES_TABLE_NAME=MovieMagic_movies
BOOKINGS_TABLE_NAME=MovieMagic_bookings
SHOWTIMES_TABLE_NAME=MovieMagic_showtimes
REVIEWS_TABLE_NAME=MovieMagic_reviews
FEEDBACK_TABLE_NAME=MovieMagic_feedback

# SNS Configuration (Optional)
ENABLE_SNS=True
SNS_TOPIC_ARN=arn:aws:sns:ap-south-1:123456789:MovieMagic-Alerts
```

**Option B: AWS CLI Configuration**
```bash
aws configure
# Enter your Access Key ID
# Enter your Secret Access Key
# Enter region: ap-south-1
# Enter output format: json
```

### **Step 4: Create DynamoDB Tables**

**Using AWS Console:**
1. Go to DynamoDB in AWS Console
2. Create tables with these specifications:

**Movies Table:**
- Table Name: `MovieMagic_movies`
- Primary Key: `movie_id` (String)
- Billing Mode: On-demand

**Users Table:**
- Table Name: `MovieMagic_users`
- Primary Key: `user_id` (String)
- Billing Mode: On-demand

**Bookings Table:**
- Table Name: `MovieMagic_bookings`
- Primary Key: `booking_id` (String)
- Billing Mode: On-demand

**Showtimes Table:**
- Table Name: `MovieMagic_showtimes`
- Primary Key: `showtime_id` (String)
- Billing Mode: On-demand

**Reviews Table:**
- Table Name: `MovieMagic_reviews`
- Primary Key: `review_id` (String)
- Billing Mode: On-demand

**Feedback Table:**
- Table Name: `MovieMagic_feedback`
- Primary Key: `feedback_id` (String)
- Billing Mode: On-demand

---

## 🧪 **Testing AWS Connection**

### **Test Script:**
```python
# test_aws_connection.py
import boto3
from botocore.exceptions import ClientError

def test_aws_connection():
    try:
        # Test DynamoDB connection
        dynamodb = boto3.resource('dynamodb', region_name='ap-south-1')
        
        # List tables
        tables = list(dynamodb.tables.all())
        print(f"✅ Connected to AWS DynamoDB")
        print(f"   Available tables: {[table.name for table in tables]}")
        
        return True
    except Exception as e:
        print(f"❌ AWS connection failed: {e}")
        return False

if __name__ == "__main__":
    test_aws_connection()
```

### **Run Test:**
```bash
python test_aws_connection.py
```

---

## 🔄 **Switching Between Backends**

### **Use Local Database (Current):**
```env
USE_AWS=False
```

### **Use AWS DynamoDB:**
```env
USE_AWS=True
AWS_ACCESS_KEY_ID=your_key
AWS_SECRET_ACCESS_KEY=your_secret
```

### **Hybrid Mode (Recommended):**
- Set `USE_AWS=True`
- System automatically falls back to local DB if AWS fails
- Best of both worlds!

---

## 💰 **AWS Costs & Free Tier**

### **DynamoDB Free Tier:**
- **25 GB** of storage
- **25 Read/Write Capacity Units**
- **2.5 million reads** per month
- **1 million writes** per month
- **Perfect for small to medium apps**

### **SNS Free Tier:**
- **1 million** publishes per month
- **100,000** HTTP/HTTPS deliveries
- **1,000** email deliveries

### **Estimated Monthly Cost (Beyond Free Tier):**
- **Small App:** $1-5/month
- **Medium App:** $10-25/month
- **Large App:** $50-100/month

---

## 🚀 **Production Deployment Benefits**

### **AWS DynamoDB Advantages:**
- **Infinite Scalability** - Handle millions of users
- **High Availability** - 99.99% uptime SLA
- **Global Distribution** - Multi-region deployment
- **Automatic Backups** - Point-in-time recovery
- **Security** - Encryption at rest and in transit
- **Performance** - Single-digit millisecond latency

### **SNS Notifications:**
- **Real-time Alerts** - Instant notifications
- **Multiple Channels** - Email, SMS, HTTP endpoints
- **Scalable Delivery** - Handle millions of notifications
- **Reliable** - Guaranteed delivery with retries

---

## 🔧 **Advanced Configuration**

### **Environment Variables (.env):**
```env
# Backend Configuration
USE_AWS=True
AWS_REGION_NAME=ap-south-1

# AWS Credentials
AWS_ACCESS_KEY_ID=AKIA...
AWS_SECRET_ACCESS_KEY=...

# DynamoDB Tables
USERS_TABLE_NAME=MovieMagic_users_prod
MOVIES_TABLE_NAME=MovieMagic_movies_prod
BOOKINGS_TABLE_NAME=MovieMagic_bookings_prod
SHOWTIMES_TABLE_NAME=MovieMagic_showtimes_prod
REVIEWS_TABLE_NAME=MovieMagic_reviews_prod
FEEDBACK_TABLE_NAME=MovieMagic_feedback_prod

# SNS Configuration
ENABLE_SNS=True
SNS_TOPIC_ARN=arn:aws:sns:ap-south-1:123456789:MovieMagic-Alerts

# Email Configuration
ENABLE_EMAIL=True
SENDER_EMAIL=noreply@moviemagic.com
SENDER_PASSWORD=your_app_password
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587

# Movie API
TMDB_API_KEY=your_tmdb_api_key

# Payment Gateway
RAZORPAY_KEY_ID=rzp_live_your_key
RAZORPAY_KEY_SECRET=your_live_secret

# SMS Service
ENABLE_SMS=True
TWILIO_ACCOUNT_SID=your_twilio_sid
TWILIO_AUTH_TOKEN=your_twilio_token
TWILIO_PHONE_NUMBER=+1234567890
```

---

## 🛡️ **Security Best Practices**

### **IAM Permissions (Minimum Required):**
```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "dynamodb:GetItem",
                "dynamodb:PutItem",
                "dynamodb:UpdateItem",
                "dynamodb:DeleteItem",
                "dynamodb:Scan",
                "dynamodb:Query"
            ],
            "Resource": "arn:aws:dynamodb:ap-south-1:*:table/MovieMagic_*"
        },
        {
            "Effect": "Allow",
            "Action": [
                "sns:Publish"
            ],
            "Resource": "arn:aws:sns:ap-south-1:*:MovieMagic-*"
        }
    ]
}
```

### **Security Checklist:**
- ✅ Use IAM roles instead of access keys (when possible)
- ✅ Enable MFA on AWS account
- ✅ Rotate access keys regularly
- ✅ Use environment variables for secrets
- ✅ Enable CloudTrail for audit logging
- ✅ Set up billing alerts

---

## 🚀 **Deployment Options**

### **1. AWS EC2 (Virtual Server):**
- Full control over environment
- Install dependencies and run Flask app
- Use Application Load Balancer for scaling

### **2. AWS Elastic Beanstalk:**
- Easy deployment platform
- Automatic scaling and load balancing
- Just upload your code

### **3. AWS Lambda + API Gateway:**
- Serverless deployment
- Pay only for requests
- Automatic scaling to zero

### **4. Docker + ECS:**
- Containerized deployment
- Easy scaling and management
- Production-ready orchestration

---

## 📊 **Monitoring & Analytics**

### **AWS CloudWatch:**
- Monitor DynamoDB performance
- Set up alarms for errors
- Track application metrics

### **Application Insights:**
- User activity tracking
- Booking conversion rates
- Popular movies and showtimes
- Revenue analytics

---

## 🎉 **You're Ready for Production!**

Your MovieMagic system now supports:

✅ **Scalable AWS DynamoDB backend**
✅ **Automatic local fallback**
✅ **Production-ready architecture**
✅ **Real-time notifications**
✅ **Secure credential management**
✅ **Cost-effective scaling**
✅ **Enterprise-grade reliability**

### **Next Steps:**
1. **Set up AWS account** (free tier)
2. **Create DynamoDB tables**
3. **Configure environment variables**
4. **Test AWS connection**
5. **Deploy to production**

**Your movie booking platform is now enterprise-ready!** 🎬🚀

---

## 📞 **Need Help?**

### **Common Issues:**
- **Credentials Error:** Check AWS access keys
- **Table Not Found:** Verify table names and region
- **Permission Denied:** Check IAM permissions
- **Connection Timeout:** Verify network connectivity

### **Support Resources:**
- AWS Documentation
- DynamoDB Developer Guide
- MovieMagic local fallback system
- Community forums and support

**Happy cloud deployment!** ☁️🎭
