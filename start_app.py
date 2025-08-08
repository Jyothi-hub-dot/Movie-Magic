#!/usr/bin/env python3
"""
Start the Flask app with proper error handling
"""

import sys
import traceback

try:
    print("🎬 Starting MovieMagic Flask App...")
    print("=" * 50)
    
    # Import and run the app
    from app_simple import app, local_db
    
    print("✅ App imported successfully")
    print("✅ Local database initialized")
    
    # Test database
    movies = local_db.get_all_movies()
    print(f"✅ Found {len(movies)} movies in database")
    
    print("🚀 Starting Flask server on http://localhost:5000")
    print("   Press Ctrl+C to stop")
    print("-" * 50)
    
    app.run(debug=True, host='0.0.0.0', port=5000)
    
except ImportError as e:
    print(f"❌ Import Error: {e}")
    print("   Make sure all required packages are installed:")
    print("   pip install flask werkzeug")
    
except Exception as e:
    print(f"❌ Error starting app: {e}")
    print("\nFull traceback:")
    traceback.print_exc()
    
    print("\n🔍 Debugging info:")
    print(f"Python version: {sys.version}")
    print(f"Current directory: {sys.path[0]}")
    
    # Try to import Flask
    try:
        import flask
        print(f"Flask version: {flask.__version__}")
    except ImportError:
        print("❌ Flask not installed")
    
    # Try to import local_db
    try:
        import local_db
        print("✅ local_db module found")
    except ImportError:
        print("❌ local_db module not found")
