"""
Streamlit Web Interface for FingerTrack Keyboard
"""

import streamlit as st
import cv2
import numpy as np
import time
from config import *
from keyboard_layout import keyboard_layout
from hand_tracker import HandTracker
from key_detector import KeyDetector
from ui_config import ui_styles

def main():
    st.set_page_config(
        page_title="FingerTrack Keyboard",
        page_icon="🎹",
        layout="wide"
    )
    
    st.title("🎹 FingerTrack Keyboard")
    st.markdown("AI Virtual Keyboard with Hand Tracking and Finger Typing Detection")
    
    # Sidebar configuration
    st.sidebar.header("Configuration")
    
    # Theme selection
    theme = st.sidebar.selectbox(
        "Choose Theme",
        ["dark", "light", "blue"],
        index=0
    )
    ui_styles.theme.set_theme(theme)
    
    # Key press delay
    key_delay = st.sidebar.slider(
        "Key Press Delay (seconds)",
        min_value=0.1,
        max_value=1.0,
        value=KEY_PRESS_DELAY,
        step=0.1
    )
    
    # Show debug info
    show_debug = st.sidebar.checkbox("Show Debug Info", value=True)
    
    # Initialize components
    if 'hand_tracker' not in st.session_state:
        st.session_state.hand_tracker = HandTracker()
        st.session_state.key_detector = KeyDetector()
        st.session_state.key_detector.set_key_press_delay(key_delay)
    
    # Update key delay
    st.session_state.key_detector.set_key_press_delay(key_delay)
    
    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("Camera Feed")
        
        # Camera input
        camera_input = st.camera_input("Take a picture")
        
        if camera_input is not None:
            # Convert to OpenCV format
            bytes_data = camera_input.getvalue()
            cv2_img = cv2.imdecode(np.frombuffer(bytes_data, np.uint8), cv2.IMREAD_COLOR)
            
            # Process hand tracking
            hand_detected = st.session_state.hand_tracker.process_frame(cv2_img)
            
            if hand_detected:
                # Get finger position
                finger_position = st.session_state.hand_tracker.get_index_finger_position()
                
                # Update key detection
                st.session_state.key_detector.update_finger_position(finger_position)
                
                # Check for key press
                pressed_key = st.session_state.key_detector.check_key_press()
                if pressed_key:
                    st.session_state.key_detector.process_key_press(pressed_key)
                    st.success(f"Key pressed: {pressed_key}")
                
                # Draw finger tip
                st.session_state.hand_tracker.draw_finger_tip(cv2_img, finger_position)
                
                # Process gestures
                if st.session_state.hand_tracker.detect_gesture('fist'):
                    st.session_state.key_detector.clear_typed_text()
                    st.info("Text cleared!")
                
                # Draw keyboard overlay
                draw_keyboard_overlay(cv2_img, st.session_state.key_detector)
            
            # Display processed image
            st.image(cv2_img, channels="BGR", use_column_width=True)
    
    with col2:
        st.subheader("Typed Text")
        
        # Text display
        typed_text = st.session_state.key_detector.get_typed_text()
        if typed_text:
            st.text_area("Your text:", typed_text, height=200)
        else:
            st.text_area("Your text:", "Start typing with your finger!", height=200)
        
        # Clear text button
        if st.button("Clear Text"):
            st.session_state.key_detector.clear_typed_text()
            st.rerun()
        
        # Debug information
        if show_debug:
            st.subheader("Debug Info")
            
            if 'hand_tracker' in st.session_state:
                hand_status = "Detected" if st.session_state.hand_tracker.hand_landmarks else "Not Detected"
                st.write(f"Hand Status: {hand_status}")
                
                current_key = st.session_state.key_detector.get_current_key()
                if current_key:
                    st.write(f"Current Key: {current_key}")
                    
                    progress = st.session_state.key_detector.get_key_press_progress()
                    st.progress(progress)
                    st.write(f"Press Progress: {progress:.1%}")
        
        # Instructions
        st.subheader("Instructions")
        st.markdown("""
        1. **Position your hand** in front of the camera
        2. **Point with index finger** at the keys
        3. **Hold finger on key** for 0.3 seconds to type
        4. **Special gestures**:
           - Fist: Clear text
           - Two fingers: Reset keyboard
           - Thumb up: Switch theme
        """)
    
    # Footer
    st.markdown("---")
    st.markdown("Built with OpenCV, MediaPipe, and Streamlit")

def draw_keyboard_overlay(frame, key_detector):
    """Draw keyboard overlay on frame"""
    all_keys = keyboard_layout.get_all_keys()
    
    for key, key_info in all_keys.items():
        x, y = key_info['x'], key_info['y']
        width, height = key_info['width'], key_info['height']
        label = key_info['label']
        
        # Determine key color
        if key_detector.is_key_pressed(key):
            color = ui_styles.get_key_color('press')
        elif key == key_detector.get_current_key():
            color = ui_styles.get_key_color('hover')
        elif key_info['is_special']:
            color = ui_styles.get_key_color('special')
        else:
            color = ui_styles.get_key_color('normal')
        
        # Draw key
        cv2.rectangle(frame, (x, y), (x + width, y + height), color, -1)
        cv2.rectangle(frame, (x, y), (x + width, y + height), 
                     ui_styles.theme.get_color('border'), 2)
        
        # Draw label
        font_face = ui_styles.font_face
        font_scale = ui_styles.font_scale if len(label) == 1 else ui_styles.font_scale * 0.7
        font_thickness = ui_styles.font_thickness
        
        (text_width, text_height), _ = cv2.getTextSize(label, font_face, font_scale, font_thickness)
        text_x = x + (width - text_width) // 2
        text_y = y + (height + text_height) // 2
        
        cv2.putText(frame, label, (text_x, text_y), font_face, 
                   font_scale, ui_styles.get_text_color(), font_thickness)

if __name__ == "__main__":
    main() 