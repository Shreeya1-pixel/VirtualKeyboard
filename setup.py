#!/usr/bin/env python3
"""
Setup script for FingerTrack Keyboard
"""

import subprocess
import sys
import os

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Error: Python 3.8 or higher is required")
        print(f"Current version: {sys.version}")
        return False
    print(f"✅ Python version: {sys.version}")
    return True

def install_requirements():
    """Install required packages"""
    print("📦 Installing required packages...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ All packages installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing packages: {e}")
        return False

def test_imports():
    """Test if all required modules can be imported"""
    print("🧪 Testing imports...")
    
    required_modules = [
        "cv2",
        "mediapipe",
        "numpy",
        "streamlit"
    ]
    
    for module in required_modules:
        try:
            __import__(module)
            print(f"✅ {module}")
        except ImportError as e:
            print(f"❌ {module}: {e}")
            return False
    
    return True

def check_webcam():
    """Check if webcam is available"""
    print("📹 Checking webcam...")
    try:
        import cv2
        cap = cv2.VideoCapture(0)
        if cap.isOpened():
            print("✅ Webcam is available")
            cap.release()
            return True
        else:
            print("❌ Webcam not available")
            return False
    except Exception as e:
        print(f"❌ Error checking webcam: {e}")
        return False

def run_demo():
    """Run the hand tracking demo"""
    print("🎯 Running hand tracking demo...")
    try:
        subprocess.run([sys.executable, "demo.py"])
    except KeyboardInterrupt:
        print("\nDemo interrupted by user")
    except Exception as e:
        print(f"❌ Error running demo: {e}")

def main():
    """Main setup function"""
    print("🎹 FingerTrack Keyboard Setup")
    print("=" * 40)
    
    # Check Python version
    if not check_python_version():
        return
    
    # Install requirements
    if not install_requirements():
        return
    
    # Test imports
    if not test_imports():
        print("❌ Some required modules could not be imported")
        return
    
    # Check webcam
    if not check_webcam():
        print("⚠️  Webcam not available - some features may not work")
    
    print("\n✅ Setup completed successfully!")
    print("\n🎮 How to run:")
    print("1. Basic demo: python demo.py")
    print("2. Full keyboard: python fingertrack_keyboard.py")
    print("3. Web interface: streamlit run app.py")
    
    # Ask if user wants to run demo
    try:
        response = input("\n🚀 Would you like to run the hand tracking demo now? (y/n): ")
        if response.lower() in ['y', 'yes']:
            run_demo()
    except KeyboardInterrupt:
        print("\nSetup cancelled by user")

if __name__ == "__main__":
    main() 