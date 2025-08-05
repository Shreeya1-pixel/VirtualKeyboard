# 🎹 FingerTrack Keyboard - Running Guide

## Quick Start Options

### 🚀 **Option 1: Demo Version (Recommended - Works Immediately)**
This version works without camera access and uses mouse interaction:
```bash
source fingertrack_env/bin/activate
python keyboard_demo.py
```
**Features:**
- ✅ No camera required
- ✅ Full keyboard interface
- ✅ Mouse click interaction
- ✅ Text display
- ✅ Theme switching
- ✅ Tested and working!

### 🎥 **Option 2: Camera Version (Requires Camera Permissions)**
This version opens your camera and overlays the keyboard:
```bash
source fingertrack_env/bin/activate
python simple_keyboard.py
```
**Features:**
- ✅ Camera feed with keyboard overlay
- ✅ Mouse interaction on camera feed
- ✅ Real-time text display
- ✅ Theme switching

### 🤖 **Option 3: Hand Tracking Version (Basic)**
This version attempts basic hand tracking without MediaPipe:
```bash
source fingertrack_env/bin/activate
python fingertrack_keyboard_simple.py
```
**Features:**
- ✅ Camera feed
- ✅ Basic hand detection (color-based)
- ✅ Finger tracking simulation
- ✅ Keyboard interaction

### 🌐 **Option 4: Web Interface**
This version runs in your browser:
```bash
source fingertrack_env/bin/activate
streamlit run app_simple.py
```
**Features:**
- ✅ Web-based interface
- ✅ Camera input
- ✅ Theme customization
- ✅ Real-time updates

## Troubleshooting

### Camera Permission Issues
If you get camera permission errors:

**macOS:**
1. Go to System Preferences > Security & Privacy > Privacy > Camera
2. Add your terminal application (Terminal.app or iTerm)
3. Restart your terminal

**Windows:**
1. Go to Settings > Privacy > Camera
2. Allow apps to access your camera
3. Restart your terminal

**Linux:**
```bash
# Install v4l-utils for camera support
sudo apt-get install v4l-utils
```

### MediaPipe Not Available
The original MediaPipe hand tracking isn't available for Python 3.13. Use the simplified versions instead:
- `keyboard_demo.py` - No camera, mouse interaction
- `simple_keyboard.py` - Camera with mouse interaction
- `fingertrack_keyboard_simple.py` - Basic hand tracking

### Virtual Environment
Always activate the virtual environment first:
```bash
source fingertrack_env/bin/activate
```

## Features Overview

### 🎯 **Core Features**
- **Virtual QWERTY Keyboard**: Full keyboard layout
- **Real-time Interaction**: Click or point to type
- **Text Display**: See your typed text in real-time
- **Special Keys**: Backspace, space, enter, etc.
- **Multiple Themes**: Dark, light, and blue themes
- **FPS Counter**: Performance monitoring

### 🎨 **UI Features**
- **Key Highlighting**: Keys glow when hovered
- **Progress Bars**: Visual feedback for key presses
- **Text Wrapping**: Long text displays properly
- **Responsive Design**: Adapts to different screen sizes

### ⌨️ **Keyboard Layout**
- **Row 1**: Numbers and symbols (`1`, `2`, `3`, etc.)
- **Row 2**: QWERTY letters (`q`, `w`, `e`, `r`, etc.)
- **Row 3**: ASDFG letters (`a`, `s`, `d`, `f`, etc.)
- **Row 4**: ZXCVB letters (`z`, `x`, `c`, `v`, etc.)
- **Row 5**: Control keys (space, enter, backspace, etc.)

## Controls

### 🖱️ **Mouse Controls**
- **Click**: Press a key
- **Hover**: Highlight a key
- **Move**: See mouse position

### ⌨️ **Keyboard Controls**
- **`q`**: Quit the application
- **`c`**: Clear typed text
- **`t`**: Switch theme
- **`Esc`**: Quit (in some versions)

### 🎭 **Themes**
- **Dark**: Classic dark theme
- **Light**: Clean light theme
- **Blue**: Modern blue theme

## Development

### 📁 **Project Structure**
```
type/
├── keyboard_demo.py              # Demo version (recommended)
├── simple_keyboard.py            # Camera version
├── fingertrack_keyboard_simple.py # Hand tracking version
├── app_simple.py                 # Web interface
├── config.py                     # Configuration
├── keyboard_layout.py            # Keyboard layout
├── key_detector.py               # Key detection logic
├── ui_config.py                  # UI styling
├── hand_tracker_simple.py        # Basic hand tracking
└── requirements.txt              # Dependencies
```

### 🔧 **Customization**
Edit `config.py` to customize:
- Key press delay
- Keyboard position and size
- Colors and themes
- Camera settings

## Future Enhancements

When MediaPipe becomes available for Python 3.13:
1. Install MediaPipe: `pip install mediapipe`
2. Use the original `fingertrack_keyboard.py`
3. Enable full hand tracking and gesture recognition

## Support

If you encounter issues:
1. Check camera permissions
2. Ensure virtual environment is activated
3. Try the demo version first
4. Check the console for error messages

## Enjoy! 🎉

The FingerTrack Keyboard is now ready to use! Start with the demo version to see the interface, then try the camera versions for the full experience. 