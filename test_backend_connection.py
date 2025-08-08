#!/usr/bin/env python3
"""
Test backend connection (AWS DynamoDB vs Local Database)
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_aws_availability():
    """Test if AWS SDK is available"""
    try:
        import boto3
        from botocore.exceptions import ClientError, NoCredentialsError
        print("✅ AWS SDK (boto3) is available")
        return True
    except ImportError:
        print("❌ AWS SDK (boto3) not installed")
        print("   Install with: pip install boto3")
        return False

def test_aws_credentials():
    """Test AWS credentials"""
    aws_access_key = os.environ.get('AWS_ACCESS_KEY_ID')
    aws_secret_key = os.environ.get('AWS_SECRET_ACCESS_KEY')
    region = os.environ.get('AWS_REGION_NAME', 'ap-south-1')
    
    print(f"\n🔑 AWS Credentials Check:")
    print(f"   Access Key: {'✅ Set' if aws_access_key else '❌ Missing'}")
    print(f"   Secret Key: {'✅ Set' if aws_secret_key else '❌ Missing'}")
    print(f"   Region: {region}")
    
    return bool(aws_access_key and aws_secret_key)

def test_aws_connection():
    """Test actual AWS DynamoDB connection"""
    try:
        import boto3
        from botocore.exceptions import ClientError, NoCredentialsError
        
        print(f"\n🔗 Testing AWS DynamoDB Connection:")
        
        # Get configuration
        region = os.environ.get('AWS_REGION_NAME', 'ap-south-1')
        aws_access_key = os.environ.get('AWS_ACCESS_KEY_ID')
        aws_secret_key = os.environ.get('AWS_SECRET_ACCESS_KEY')
        
        # Initialize DynamoDB
        if aws_access_key and aws_secret_key:
            dynamodb = boto3.resource(
                'dynamodb',
                region_name=region,
                aws_access_key_id=aws_access_key,
                aws_secret_access_key=aws_secret_key
            )
        else:
            dynamodb = boto3.resource('dynamodb', region_name=region)
        
        # Test connection by listing tables
        tables = list(dynamodb.tables.all())
        table_names = [table.name for table in tables]
        
        print(f"   ✅ Connection successful!")
        print(f"   Region: {region}")
        print(f"   Available tables: {len(table_names)}")
        
        if table_names:
            print(f"   Tables: {', '.join(table_names[:5])}")
            if len(table_names) > 5:
                print(f"   ... and {len(table_names) - 5} more")
        
        # Check for MovieMagic tables
        moviemagic_tables = [name for name in table_names if 'MovieMagic' in name]
        if moviemagic_tables:
            print(f"   🎬 MovieMagic tables found: {', '.join(moviemagic_tables)}")
        else:
            print(f"   ⚠️ No MovieMagic tables found")
            print(f"      You may need to create the tables first")
        
        return True
        
    except NoCredentialsError:
        print(f"   ❌ AWS credentials not found")
        print(f"      Set AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY")
        return False
    except ClientError as e:
        print(f"   ❌ AWS connection failed: {e}")
        return False
    except Exception as e:
        print(f"   ❌ Unexpected error: {e}")
        return False

def test_local_database():
    """Test local database"""
    try:
        import local_db
        
        print(f"\n💾 Testing Local Database:")
        
        # Initialize local database
        local_db.initialize_sample_data()
        
        # Test basic operations
        movies = local_db.get_all_movies()
        print(f"   ✅ Local database working")
        print(f"   Movies in database: {len(movies)}")
        
        if movies:
            sample_movie = movies[0]
            print(f"   Sample movie: {sample_movie.get('title', 'Unknown')}")
        
        return True
        
    except Exception as e:
        print(f"   ❌ Local database error: {e}")
        return False

def test_environment_configuration():
    """Test environment configuration"""
    print(f"\n⚙️ Environment Configuration:")
    
    use_aws = os.environ.get('USE_AWS', 'False').lower() == 'true'
    print(f"   USE_AWS: {use_aws}")
    
    # Check table names
    table_names = {
        'USERS_TABLE_NAME': os.environ.get('USERS_TABLE_NAME', 'MovieMagic_users'),
        'MOVIES_TABLE_NAME': os.environ.get('MOVIES_TABLE_NAME', 'MovieMagic_movies'),
        'BOOKINGS_TABLE_NAME': os.environ.get('BOOKINGS_TABLE_NAME', 'MovieMagic_bookings'),
        'SHOWTIMES_TABLE_NAME': os.environ.get('SHOWTIMES_TABLE_NAME', 'MovieMagic_showtimes'),
        'REVIEWS_TABLE_NAME': os.environ.get('REVIEWS_TABLE_NAME', 'MovieMagic_reviews'),
        'FEEDBACK_TABLE_NAME': os.environ.get('FEEDBACK_TABLE_NAME', 'MovieMagic_feedback'),
    }
    
    print(f"   Table Names:")
    for key, value in table_names.items():
        print(f"     {key}: {value}")
    
    # Check other services
    enable_sns = os.environ.get('ENABLE_SNS', 'False').lower() == 'true'
    sns_topic = os.environ.get('SNS_TOPIC_ARN')
    
    print(f"   SNS Enabled: {enable_sns}")
    if sns_topic:
        print(f"   SNS Topic: {sns_topic}")

def main():
    """Main test function"""
    print("🧪 MovieMagic Backend Connection Test")
    print("=" * 60)
    
    # Test AWS availability
    aws_available = test_aws_availability()
    
    if aws_available:
        # Test AWS credentials
        credentials_ok = test_aws_credentials()
        
        if credentials_ok:
            # Test AWS connection
            aws_connection_ok = test_aws_connection()
        else:
            aws_connection_ok = False
    else:
        aws_connection_ok = False
    
    # Test local database
    local_db_ok = test_local_database()
    
    # Test environment configuration
    test_environment_configuration()
    
    # Summary
    print(f"\n📊 Test Summary:")
    print(f"   AWS SDK Available: {'✅' if aws_available else '❌'}")
    print(f"   AWS Connection: {'✅' if aws_connection_ok else '❌'}")
    print(f"   Local Database: {'✅' if local_db_ok else '❌'}")
    
    # Recommendations
    print(f"\n💡 Recommendations:")
    
    if aws_connection_ok:
        print(f"   🚀 AWS backend is ready! Set USE_AWS=True to enable")
    elif aws_available:
        print(f"   🔧 AWS SDK available but connection failed")
        print(f"      Check credentials and table setup")
    else:
        print(f"   📦 Install AWS SDK: pip install boto3")
    
    if local_db_ok:
        print(f"   💾 Local database is working as fallback")
    else:
        print(f"   ⚠️ Local database has issues")
    
    # Final status
    if aws_connection_ok:
        print(f"\n🎉 Backend Status: AWS DynamoDB Ready!")
    elif local_db_ok:
        print(f"\n🎉 Backend Status: Local Database Ready!")
    else:
        print(f"\n❌ Backend Status: Issues detected!")

if __name__ == "__main__":
    main()
