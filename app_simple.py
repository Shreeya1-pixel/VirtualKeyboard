"""
Streamlit Web Interface for FingerTrack Keyboard (Simplified)
Works without MediaPipe - uses camera input and mouse interaction
"""

import streamlit as st
import cv2
import numpy as np
import time
from config import *
from keyboard_layout import keyboard_layout
from key_detector import KeyDetector
from ui_config import ui_styles

def main():
    st.set_page_config(
        page_title="FingerTrack Keyboard",
        page_icon="🎹",
        layout="wide"
    )
    
    st.title("🎹 FingerTrack Keyboard")
    st.markdown("AI Virtual Keyboard with Camera Input and Mouse Interaction")
    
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
    if 'key_detector' not in st.session_state:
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
            
            # Draw keyboard overlay
            draw_keyboard_overlay(cv2_img, st.session_state.key_detector)
            
            # Display processed image
            st.image(cv2_img, channels="BGR", use_column_width=True)
            
            # Add mouse interaction instructions
            st.info("💡 **Tip**: Use the camera to take a picture, then click on the displayed image to interact with keys!")
    
    with col2:
        st.subheader("Typed Text")
        
        # Text display
        typed_text = st.session_state.key_detector.get_typed_text()
        if typed_text:
            st.text_area("Your text:", typed_text, height=200)
        else:
            st.text_area("Your text:", "Start typing with your mouse!", height=200)
        
        # Clear text button
        if st.button("Clear Text"):
            st.session_state.key_detector.clear_typed_text()
            st.rerun()
        
        # Debug information
        if show_debug:
            st.subheader("Debug Info")
            st.write("Camera input detected")
            st.write("Keyboard overlay active")
        
        # Instructions
        st.subheader("Instructions")
        st.markdown("""
        1. **Take a photo** using the camera
        2. **Click on keys** in the displayed image
        3. **Watch your text** appear in the text area
        4. **Use special keys** like backspace, space, enter
        5. **Switch themes** using the sidebar
        """)
    
    # Footer
    st.markdown("---")
    st.markdown("Built with OpenCV and Streamlit")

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