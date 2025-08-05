# 🎹 FingerTrack Keyboard - Web Version

## 🌟 **Minority Report-Style Virtual Keyboard**

Experience the future of typing with your hands! This web-based virtual keyboard features:

- **🎥 Live Camera Feed** - Your webcam as the background
- **✨ Glassmorphism Design** - Transparent, futuristic UI
- **👆 Finger Tracking** - Point with your index finger to type
- **🎨 Color-Coded Keys** - Vowels (red), consonants (blue), special keys (gold)
- **🔊 Audio Feedback** - Beep sounds on key press
- **📱 Responsive Design** - Works on desktop, laptop, and tablet
- **⚡ Real-time Interaction** - 200ms hover-to-press detection
- **💾 Word Memory** - Automatically saves typed words to history
- **🔄 Click to Reuse** - Click any word in history to insert it

## 🚀 **Quick Start**

### Option 1: Python Server (Recommended)
```bash
# Start the server
python server.py

# Your browser will open automatically to:
# http://localhost:8000
```

### Option 2: Direct File Opening
```bash
# Simply open index.html in your browser
# Note: Camera access may be limited without a server
```

### Option 3: Live Server (VS Code)
1. Install "Live Server" extension in VS Code
2. Right-click on `index.html`
3. Select "Open with Live Server"

## 🎯 **How to Use**

### 1. **Camera Permission**
- Click "Enable Camera" when prompted
- Allow camera access in your browser
- Your webcam feed will appear as the background

### 2. **Hand Detection**
- Show your hand to the camera
- The system will detect your hand automatically
- A glowing cursor will follow your index finger

### 3. **Typing**
- Point your index finger at any key
- Hold for 200ms to press the key
- Watch your text appear in the display area
- Hear audio feedback on each key press

### 4. **Special Keys**
- **Space** - Large gold key for spaces (saves current word)
- **Enter** - Green key for new lines (saves current word)
- **Backspace** - Red key to delete characters
- **Tab** - For indentation

### 5. **Word History**
- **Automatic Saving** - Words are saved when you press Space or Enter
- **Visual Feedback** - New words are highlighted with animation
- **Click to Insert** - Click any word in history to reuse it
- **Clear History** - Use the "Clear History" button to reset

## 🎨 **Design Features**

### **Glassmorphism Effects**
- Transparent keys with backdrop blur
- Soft glows and shadows
- Rounded corners and smooth animations
- Color-coded borders for different key types

### **Color Coding**
- **🔴 Vowels** (A, E, I, O, U) - Red borders
- **🔵 Consonants** - Blue borders  
- **🟡 Special Keys** - Gold borders
- **🟢 Enter** - Green border
- **🔴 Backspace** - Red border

### **Animations**
- Hover effects with scale and glow
- Press animations with visual feedback
- Smooth transitions between states
- Finger cursor with glow effect

## 🛠️ **Technical Details**

### **Technologies Used**
- **HTML5** - Structure and semantic markup
- **CSS3** - Glassmorphism effects and animations
- **JavaScript** - Hand tracking and interaction logic
- **MediaPipe** - Hand landmark detection
- **Web Audio API** - Sound effects

### **Browser Compatibility**
- ✅ Chrome (recommended)
- ✅ Firefox
- ✅ Safari
- ✅ Edge
- ⚠️ Requires HTTPS for camera access on some browsers

### **Performance**
- 60 FPS hand tracking
- Real-time key detection
- Optimized for smooth interactions
- Responsive design for all screen sizes

## 🔧 **Customization**

### **Modifying Key Layout**
Edit the keyboard structure in `index.html`:
```html
<div class="keyboard-row">
    <div class="key consonant" data-key="q">Q</div>
    <div class="key vowel" data-key="e">E</div>
    <!-- Add more keys -->
</div>
```

### **Changing Colors**
Modify CSS variables in the `<style>` section:
```css
.key.vowel {
    border-color: rgba(255, 107, 107, 0.6); /* Red for vowels */
}

.key.consonant {
    border-color: rgba(107, 142, 255, 0.6); /* Blue for consonants */
}
```

### **Adjusting Sensitivity**
Change the key press delay in JavaScript:
```javascript
keyPressTimeout = setTimeout(() => {
    pressKey(key);
}, 200); // 200ms delay
```

## 🎮 **Controls**

### **Mouse Controls** (Fallback)
- **Click** - Press a key instantly
- **Hover** - Highlight a key
- **Move** - See visual feedback

### **Keyboard Controls**
- **ESC** - Close the app
- **F11** - Fullscreen mode

### **Touch Controls** (Mobile)
- **Tap** - Press a key
- **Hold** - Alternative key press method

## 🐛 **Troubleshooting**

### **Camera Not Working**
1. Check browser permissions
2. Ensure HTTPS connection (for some browsers)
3. Try refreshing the page
4. Check if another app is using the camera

### **Hand Not Detected**
1. Ensure good lighting
2. Show your hand clearly to the camera
3. Keep your hand within the camera view
4. Try moving your hand slowly

### **Keys Not Responding**
1. Check if hand is being detected
2. Ensure finger is pointing at the key
3. Hold position for 200ms
4. Try clicking with mouse as fallback

### **Performance Issues**
1. Close other browser tabs
2. Reduce browser window size
3. Check system resources
4. Try a different browser

## 🌟 **Future Enhancements**

### **Planned Features**
- [ ] Multiple hand gestures (fist, peace sign, etc.)
- [ ] Custom keyboard layouts
- [ ] Voice commands
- [ ] Text-to-speech output
- [ ] Save/load text functionality
- [ ] Multiple themes and skins
- [ ] Gesture shortcuts (swipe, pinch, etc.)

### **Advanced Features**
- [ ] Machine learning for better hand detection
- [ ] Multi-language support
- [ ] Accessibility features
- [ ] Mobile app version
- [ ] VR/AR integration

## 📱 **Mobile Experience**

The keyboard is fully responsive and works on:
- **Desktop** - Full experience with hand tracking
- **Laptop** - Optimized for built-in webcams
- **Tablet** - Touch-friendly interface
- **Mobile** - Touch controls with camera access

## 🎉 **Enjoy the Future!**

This is your gateway to Minority Report-style computing! Point, gesture, and type in the air with your hands. The future of human-computer interaction is here.

---

**Built with ❤️ using modern web technologies** 