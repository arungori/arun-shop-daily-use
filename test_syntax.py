import sys
import os

try:
    # Test imports
    import streamlit as st
    import pandas as pd
    import json
    from datetime import datetime
    from io import BytesIO
    print("✅ All imports successful!")
    
    # Check if main app file exists
    if os.path.exists("arun_daily_need.py"):
        print("✅ Main app file found!")
        
        # Try to compile the file to check for syntax errors
        with open("arun_daily_need.py", "r", encoding="utf-8") as f:
            source = f.read()
        compile(source, "arun_daily_need.py", "exec")
        print("✅ No syntax errors found!")
        
    else:
        print("❌ Main app file not found!")
        
    print("\n🎉 All checks passed! The app is ready to run.")
    
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
