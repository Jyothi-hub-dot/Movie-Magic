#!/usr/bin/env python3
"""
DynamoDB Table Setup Script for MovieMagic
Creates all required tables with proper indexes for the cinema booking system.
"""

import boto3
import os
from dotenv import load_dotenv
import time

# Load environment variables
load_dotenv()

# AWS Configuration
AWS_REGION_NAME = os.environ.get('AWS_REGION_NAME', 'ap-south-1')

# Table Names
USERS_TABLE_NAME = os.environ.get('USERS_TABLE_NAME', 'MovieMagic_users')
MOVIES_TABLE_NAME = os.environ.get('MOVIES_TABLE_NAME', 'MovieMagic_movies')
BOOKINGS_TABLE_NAME = os.environ.get('BOOKINGS_TABLE_NAME', 'MovieMagic_bookings')
SHOWTIMES_TABLE_NAME = os.environ.get('SHOWTIMES_TABLE_NAME', 'MovieMagic_showtimes')
REVIEWS_TABLE_NAME = os.environ.get('REVIEWS_TABLE_NAME', 'MovieMagic_reviews')
FEEDBACK_TABLE_NAME = os.environ.get('FEEDBACK_TABLE_NAME', 'MovieMagic_feedback')

def create_dynamodb_client():
    """Create DynamoDB client"""
    return boto3.client('dynamodb', region_name=AWS_REGION_NAME)

def wait_for_table_active(dynamodb_client, table_name):
    """Wait for table to become active"""
    print(f"⏳ Waiting for table {table_name} to become active...")
    waiter = dynamodb_client.get_waiter('table_exists')
    waiter.wait(TableName=table_name)
    print(f"✅ Table {table_name} is now active!")

def create_users_table(dynamodb_client):
    """Create MovieMagic_users table"""
    print(f"🔧 Creating {USERS_TABLE_NAME} table...")
    
    try:
        response = dynamodb_client.create_table(
            TableName=USERS_TABLE_NAME,
            KeySchema=[
                {
                    'AttributeName': 'email',
                    'KeyType': 'HASH'  # Partition key
                }
            ],
            AttributeDefinitions=[
                {
                    'AttributeName': 'email',
                    'AttributeType': 'S'
                },
                {
                    'AttributeName': 'user_id',
                    'AttributeType': 'S'
                }
            ],
            GlobalSecondaryIndexes=[
                {
                    'IndexName': 'UserIdIndex',
                    'KeySchema': [
                        {
                            'AttributeName': 'user_id',
                            'KeyType': 'HASH'
                        }
                    ],
                    'Projection': {
                        'ProjectionType': 'ALL'
                    },
                    'ProvisionedThroughput': {
                        'ReadCapacityUnits': 5,
                        'WriteCapacityUnits': 5
                    }
                }
            ],
            BillingMode='PAY_PER_REQUEST'
        )
        wait_for_table_active(dynamodb_client, USERS_TABLE_NAME)
        return True
    except dynamodb_client.exceptions.ResourceInUseException:
        print(f"⚠️  Table {USERS_TABLE_NAME} already exists")
        return False

def create_movies_table(dynamodb_client):
    """Create MovieMagic_movies table"""
    print(f"🔧 Creating {MOVIES_TABLE_NAME} table...")
    
    try:
        response = dynamodb_client.create_table(
            TableName=MOVIES_TABLE_NAME,
            KeySchema=[
                {
                    'AttributeName': 'movie_id',
                    'KeyType': 'HASH'  # Partition key
                }
            ],
            AttributeDefinitions=[
                {
                    'AttributeName': 'movie_id',
                    'AttributeType': 'S'
                },
                {
                    'AttributeName': 'genre',
                    'AttributeType': 'S'
                }
            ],
            GlobalSecondaryIndexes=[
                {
                    'IndexName': 'GenreIndex',
                    'KeySchema': [
                        {
                            'AttributeName': 'genre',
                            'KeyType': 'HASH'
                        }
                    ],
                    'Projection': {
                        'ProjectionType': 'ALL'
                    },
                    'ProvisionedThroughput': {
                        'ReadCapacityUnits': 5,
                        'WriteCapacityUnits': 5
                    }
                }
            ],
            BillingMode='PAY_PER_REQUEST'
        )
        wait_for_table_active(dynamodb_client, MOVIES_TABLE_NAME)
        return True
    except dynamodb_client.exceptions.ResourceInUseException:
        print(f"⚠️  Table {MOVIES_TABLE_NAME} already exists")
        return False

def create_showtimes_table(dynamodb_client):
    """Create MovieMagic_showtimes table"""
    print(f"🔧 Creating {SHOWTIMES_TABLE_NAME} table...")
    
    try:
        response = dynamodb_client.create_table(
            TableName=SHOWTIMES_TABLE_NAME,
            KeySchema=[
                {
                    'AttributeName': 'showtime_id',
                    'KeyType': 'HASH'  # Partition key
                }
            ],
            AttributeDefinitions=[
                {
                    'AttributeName': 'showtime_id',
                    'AttributeType': 'S'
                },
                {
                    'AttributeName': 'movie_id',
                    'AttributeType': 'S'
                },
                {
                    'AttributeName': 'show_date',
                    'AttributeType': 'S'
                }
            ],
            GlobalSecondaryIndexes=[
                {
                    'IndexName': 'MovieIndex',
                    'KeySchema': [
                        {
                            'AttributeName': 'movie_id',
                            'KeyType': 'HASH'
                        },
                        {
                            'AttributeName': 'show_date',
                            'KeyType': 'RANGE'
                        }
                    ],
                    'Projection': {
                        'ProjectionType': 'ALL'
                    },
                    'ProvisionedThroughput': {
                        'ReadCapacityUnits': 5,
                        'WriteCapacityUnits': 5
                    }
                }
            ],
            BillingMode='PAY_PER_REQUEST'
        )
        wait_for_table_active(dynamodb_client, SHOWTIMES_TABLE_NAME)
        return True
    except dynamodb_client.exceptions.ResourceInUseException:
        print(f"⚠️  Table {SHOWTIMES_TABLE_NAME} already exists")
        return False

def create_bookings_table(dynamodb_client):
    """Create MovieMagic_bookings table"""
    print(f"🔧 Creating {BOOKINGS_TABLE_NAME} table...")
    
    try:
        response = dynamodb_client.create_table(
            TableName=BOOKINGS_TABLE_NAME,
            KeySchema=[
                {
                    'AttributeName': 'booking_id',
                    'KeyType': 'HASH'  # Partition key
                }
            ],
            AttributeDefinitions=[
                {
                    'AttributeName': 'booking_id',
                    'AttributeType': 'S'
                },
                {
                    'AttributeName': 'user_id',
                    'AttributeType': 'S'
                },
                {
                    'AttributeName': 'showtime_id',
                    'AttributeType': 'S'
                },
                {
                    'AttributeName': 'created_at',
                    'AttributeType': 'S'
                }
            ],
            GlobalSecondaryIndexes=[
                {
                    'IndexName': 'UserIndex',
                    'KeySchema': [
                        {
                            'AttributeName': 'user_id',
                            'KeyType': 'HASH'
                        },
                        {
                            'AttributeName': 'created_at',
                            'KeyType': 'RANGE'
                        }
                    ],
                    'Projection': {
                        'ProjectionType': 'ALL'
                    },
                    'ProvisionedThroughput': {
                        'ReadCapacityUnits': 5,
                        'WriteCapacityUnits': 5
                    }
                },
                {
                    'IndexName': 'ShowtimeIndex',
                    'KeySchema': [
                        {
                            'AttributeName': 'showtime_id',
                            'KeyType': 'HASH'
                        }
                    ],
                    'Projection': {
                        'ProjectionType': 'ALL'
                    },
                    'ProvisionedThroughput': {
                        'ReadCapacityUnits': 5,
                        'WriteCapacityUnits': 5
                    }
                }
            ],
            BillingMode='PAY_PER_REQUEST'
        )
        wait_for_table_active(dynamodb_client, BOOKINGS_TABLE_NAME)
        return True
    except dynamodb_client.exceptions.ResourceInUseException:
        print(f"⚠️  Table {BOOKINGS_TABLE_NAME} already exists")
        return False

def create_reviews_table(dynamodb_client):
    """Create MovieMagic_reviews table"""
    print(f"🔧 Creating {REVIEWS_TABLE_NAME} table...")
    
    try:
        response = dynamodb_client.create_table(
            TableName=REVIEWS_TABLE_NAME,
            KeySchema=[
                {
                    'AttributeName': 'review_id',
                    'KeyType': 'HASH'  # Partition key
                }
            ],
            AttributeDefinitions=[
                {
                    'AttributeName': 'review_id',
                    'AttributeType': 'S'
                },
                {
                    'AttributeName': 'movie_id',
                    'AttributeType': 'S'
                },
                {
                    'AttributeName': 'user_id',
                    'AttributeType': 'S'
                },
                {
                    'AttributeName': 'created_at',
                    'AttributeType': 'S'
                }
            ],
            GlobalSecondaryIndexes=[
                {
                    'IndexName': 'MovieIndex',
                    'KeySchema': [
                        {
                            'AttributeName': 'movie_id',
                            'KeyType': 'HASH'
                        },
                        {
                            'AttributeName': 'created_at',
                            'KeyType': 'RANGE'
                        }
                    ],
                    'Projection': {
                        'ProjectionType': 'ALL'
                    },
                    'ProvisionedThroughput': {
                        'ReadCapacityUnits': 5,
                        'WriteCapacityUnits': 5
                    }
                },
                {
                    'IndexName': 'UserIndex',
                    'KeySchema': [
                        {
                            'AttributeName': 'user_id',
                            'KeyType': 'HASH'
                        },
                        {
                            'AttributeName': 'created_at',
                            'KeyType': 'RANGE'
                        }
                    ],
                    'Projection': {
                        'ProjectionType': 'ALL'
                    },
                    'ProvisionedThroughput': {
                        'ReadCapacityUnits': 5,
                        'WriteCapacityUnits': 5
                    }
                }
            ],
            BillingMode='PAY_PER_REQUEST'
        )
        wait_for_table_active(dynamodb_client, REVIEWS_TABLE_NAME)
        return True
    except dynamodb_client.exceptions.ResourceInUseException:
        print(f"⚠️  Table {REVIEWS_TABLE_NAME} already exists")
        return False

def create_feedback_table(dynamodb_client):
    """Create MovieMagic_feedback table"""
    print(f"🔧 Creating {FEEDBACK_TABLE_NAME} table...")
    
    try:
        response = dynamodb_client.create_table(
            TableName=FEEDBACK_TABLE_NAME,
            KeySchema=[
                {
                    'AttributeName': 'feedback_id',
                    'KeyType': 'HASH'  # Partition key
                }
            ],
            AttributeDefinitions=[
                {
                    'AttributeName': 'feedback_id',
                    'AttributeType': 'S'
                },
                {
                    'AttributeName': 'user_id',
                    'AttributeType': 'S'
                },
                {
                    'AttributeName': 'created_at',
                    'AttributeType': 'S'
                }
            ],
            GlobalSecondaryIndexes=[
                {
                    'IndexName': 'UserIndex',
                    'KeySchema': [
                        {
                            'AttributeName': 'user_id',
                            'KeyType': 'HASH'
                        },
                        {
                            'AttributeName': 'created_at',
                            'KeyType': 'RANGE'
                        }
                    ],
                    'Projection': {
                        'ProjectionType': 'ALL'
                    },
                    'ProvisionedThroughput': {
                        'ReadCapacityUnits': 5,
                        'WriteCapacityUnits': 5
                    }
                }
            ],
            BillingMode='PAY_PER_REQUEST'
        )
        wait_for_table_active(dynamodb_client, FEEDBACK_TABLE_NAME)
        return True
    except dynamodb_client.exceptions.ResourceInUseException:
        print(f"⚠️  Table {FEEDBACK_TABLE_NAME} already exists")
        return False

def main():
    """Main function to create all tables"""
    print("🎬 MovieMagic DynamoDB Setup")
    print("=" * 50)
    
    try:
        dynamodb_client = create_dynamodb_client()
        print(f"🔗 Connected to DynamoDB in region: {AWS_REGION_NAME}")
        
        # Create all tables
        tables_created = []
        
        if create_users_table(dynamodb_client):
            tables_created.append(USERS_TABLE_NAME)
            
        if create_movies_table(dynamodb_client):
            tables_created.append(MOVIES_TABLE_NAME)
            
        if create_showtimes_table(dynamodb_client):
            tables_created.append(SHOWTIMES_TABLE_NAME)
            
        if create_bookings_table(dynamodb_client):
            tables_created.append(BOOKINGS_TABLE_NAME)
            
        if create_reviews_table(dynamodb_client):
            tables_created.append(REVIEWS_TABLE_NAME)
            
        if create_feedback_table(dynamodb_client):
            tables_created.append(FEEDBACK_TABLE_NAME)
        
        print("\n" + "=" * 50)
        print("🎉 DynamoDB Setup Complete!")
        
        if tables_created:
            print(f"✅ Created {len(tables_created)} new tables:")
            for table in tables_created:
                print(f"   • {table}")
        else:
            print("ℹ️  All tables already exist")
            
        print("\n🚀 Ready to run the MovieMagic application!")
        
    except Exception as e:
        print(f"❌ Error setting up DynamoDB: {str(e)}")
        print("Please check your AWS credentials and region settings.")

if __name__ == "__main__":
    main()
