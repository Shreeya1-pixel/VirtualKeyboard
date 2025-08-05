#!/usr/bin/env python3
"""
Camera Version Runner for FingerTrack Keyboard
This script attempts to run the camera version with proper error handling
"""

import sys
import subprocess
import os

def check_camera_permissions():
    """Check and provide instructions for camera permissions"""
    print("📹 Camera Permission Check")
    print("=" * 40)
    
    # On macOS, check if camera permissions are granted
    if sys.platform == "darwin":
        print("On macOS, you need to grant camera permissions:")
        print("1. Go to System Preferences > Security & Privacy > Privacy")
        print("2. Select 'Camera' from the left sidebar")
        print("3. Make sure your terminal/IDE is checked")
        print("4. If not, click the lock icon and add your terminal/IDE")
        print()
        
        # Try to check camera access
        try:
            import cv2
            cap = cv2.VideoCapture(0)
            if cap.isOpened():
                print("✅ Camera access granted!")
                cap.release()
                return True
            else:
                print("❌ Camera access denied or camera not available")
                return False
        except Exception as e:
            print(f"❌ Error checking camera: {e}")
            return False
    
    return True

def run_camera_version():
    """Run the camera version of the keyboard"""
    print("🎹 Starting FingerTrack Keyboard (Camera Version)")
    print("=" * 50)
    
    # Check camera permissions first
    if not check_camera_permissions():
        print("\n⚠️  Camera access issues detected.")
        print("Please grant camera permissions and try again.")
        print("Alternatively, run the demo version: python keyboard_demo.py")
        return False
    
    # Try to run the camera version
    try:
        print("🚀 Launching camera version...")
        subprocess.run([sys.executable, "simple_keyboard.py"])
        return True
    except KeyboardInterrupt:
        print("\n👋 Camera version stopped by user")
        return True
    except Exception as e:
        print(f"❌ Error running camera version: {e}")
        return False

def main():
    """Main function"""
    print("🎹 FingerTrack Keyboard - Camera Version Launcher")
    print("=" * 55)
    
    # Check if we're in the virtual environment
    if not hasattr(sys, 'real_prefix') and not (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
        print("⚠️  Warning: Not running in a virtual environment")
        print("It's recommended to activate the virtual environment first:")
        print("source fingertrack_env/bin/activate")
        print()
    
    # Check if required files exist
    required_files = ["simple_keyboard.py", "config.py", "keyboard_layout.py"]
    missing_files = [f for f in required_files if not os.path.exists(f)]
    
    if missing_files:
        print(f"❌ Missing required files: {missing_files}")
        return False
    
    # Run the camera version
    success = run_camera_version()
    
    if not success:
        print("\n💡 Alternative options:")
        print("1. Run demo version (no camera): python keyboard_demo.py")
        print("2. Run test version: python test_keyboard.py")
        print("3. Check camera permissions and try again")
    
    return success

if __name__ == "__main__":
    main() 