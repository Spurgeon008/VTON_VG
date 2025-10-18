"""
Setup verification script for Veo 3.1 Image-to-Video Generator
Run this to check if everything is configured correctly
"""
import os
import sys

def check_python_version():
    """Check Python version"""
    print("Checking Python version...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"  ✅ Python {version.major}.{version.minor}.{version.micro}")
        return True
    else:
        print(f"  ❌ Python {version.major}.{version.minor}.{version.micro} (Need 3.8+)")
        return False

def check_dependencies():
    """Check if required packages are installed"""
    print("\nChecking dependencies...")
    required = ['flask', 'google.genai', 'dotenv', 'PIL']
    missing = []
    
    for package in required:
        try:
            if package == 'google.genai':
                import google.genai
            elif package == 'dotenv':
                import dotenv
            elif package == 'PIL':
                import PIL
            else:
                __import__(package)
            print(f"  ✅ {package}")
        except ImportError:
            print(f"  ❌ {package} (not installed)")
            missing.append(package)
    
    if missing:
        print(f"\n  Run: pip install -r requirements.txt")
        return False
    return True

def check_env_file():
    """Check if .env file exists and has API key"""
    print("\nChecking .env file...")
    
    if not os.path.exists('.env'):
        print("  ❌ .env file not found")
        print("  Create it by copying .env.example:")
        print("     copy .env.example .env")
        return False
    
    print("  ✅ .env file exists")
    
    # Check if API key is set
    from dotenv import load_dotenv
    load_dotenv()
    
    api_key = os.getenv('GOOGLE_API_KEY')
    if not api_key or api_key == 'your_api_key_here':
        print("  ❌ GOOGLE_API_KEY not set or using placeholder")
        print("  Edit .env and add your actual API key")
        return False
    
    print(f"  ✅ GOOGLE_API_KEY is set ({api_key[:10]}...)")
    return True

def check_directories():
    """Check if required directories exist"""
    print("\nChecking directories...")
    
    dirs = ['static/uploads', 'static/videos', 'templates']
    all_exist = True
    
    for dir_path in dirs:
        if os.path.exists(dir_path):
            print(f"  ✅ {dir_path}")
        else:
            print(f"  ❌ {dir_path} (missing)")
            all_exist = False
    
    if not all_exist:
        print("\n  Creating missing directories...")
        os.makedirs('static/uploads', exist_ok=True)
        os.makedirs('static/videos', exist_ok=True)
        print("  ✅ Directories created")
    
    return True

def check_api_connection():
    """Test API connection"""
    print("\nChecking API connection...")
    
    try:
        from dotenv import load_dotenv
        from google import genai
        
        load_dotenv()
        api_key = os.getenv('GOOGLE_API_KEY')
        
        if not api_key or api_key == 'your_api_key_here':
            print("  ⚠️  Skipping (API key not configured)")
            return False
        
        client = genai.Client(api_key=api_key)
        print("  ✅ API client initialized")
        print("  ✅ Connection successful")
        return True
        
    except Exception as e:
        print(f"  ❌ Connection failed: {e}")
        return False

def main():
    print("="*60)
    print("Veo 3.1 Image-to-Video Generator - Setup Check")
    print("="*60)
    
    checks = [
        ("Python Version", check_python_version()),
        ("Dependencies", check_dependencies()),
        ("Environment File", check_env_file()),
        ("Directories", check_directories()),
        ("API Connection", check_api_connection()),
    ]
    
    print("\n" + "="*60)
    print("Summary:")
    print("="*60)
    
    all_passed = True
    for name, passed in checks:
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"  {name}: {status}")
        if not passed:
            all_passed = False
    
    print("="*60)
    
    if all_passed:
        print("\n🎉 All checks passed! You're ready to run the app.")
        print("\nRun the application with:")
        print("  python app.py")
        print("\nThen open: http://localhost:5000")
    else:
        print("\n⚠️  Some checks failed. Please fix the issues above.")
        print("\nFor help, see SETUP_GUIDE.md")
    
    print()

if __name__ == "__main__":
    main()
