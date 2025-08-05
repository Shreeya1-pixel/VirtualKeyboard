"""
Test script to visualize keyboard layout
"""

import cv2
import numpy as np
from keyboard_layout import keyboard_layout
from ui_config import ui_styles

def main():
    print("🎹 Keyboard Layout Test")
    print("This script shows the keyboard layout without hand tracking")
    print("Press 'q' to quit")
    
    # Create a blank canvas
    canvas = np.zeros((720, 1280, 3), dtype=np.uint8)
    
    # Set background color
    canvas[:] = ui_styles.get_background_color()
    
    while True:
        # Create a copy of the canvas
        frame = canvas.copy()
        
        # Draw keyboard
        draw_keyboard(frame)
        
        # Draw instructions
        cv2.putText(frame, "Keyboard Layout Test", (50, 50), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
        cv2.putText(frame, "Press 'q' to quit", (50, frame.shape[0] - 50), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        # Display frame
        cv2.imshow('Keyboard Layout Test', frame)
        
        # Handle key events
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            break
        elif key == ord('t'):
            # Switch theme
            new_theme = ui_styles.theme.switch_theme()
            print(f"Theme switched to: {new_theme}")
            # Update background
            canvas[:] = ui_styles.get_background_color()
    
    cv2.destroyAllWindows()
    print("Test finished!")

def draw_keyboard(frame):
    """Draw the keyboard layout"""
    all_keys = keyboard_layout.get_all_keys()
    
    for key, key_info in all_keys.items():
        x, y = key_info['x'], key_info['y']
        width, height = key_info['width'], key_info['height']
        label = key_info['label']
        
        # Determine key color
        if key_info['is_special']:
            color = ui_styles.get_key_color('special')
        else:
            color = ui_styles.get_key_color('normal')
        
        # Draw key background
        cv2.rectangle(frame, (x, y), (x + width, y + height), color, -1)
        cv2.rectangle(frame, (x, y), (x + width, y + height), 
                     ui_styles.theme.get_color('border'), 2)
        
        # Draw key label
        draw_key_label(frame, x, y, width, height, label)
        
        # Draw key coordinates (for debugging)
        coord_text = f"({x},{y})"
        cv2.putText(frame, coord_text, (x, y - 5), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.3, (200, 200, 200), 1)

def draw_key_label(frame, x, y, width, height, label):
    """Draw key label text"""
    font_face = ui_styles.font_face
    font_scale = ui_styles.font_scale if len(label) == 1 else ui_styles.font_scale * 0.7
    font_thickness = ui_styles.font_thickness
    
    # Get text size
    (text_width, text_height), baseline = cv2.getTextSize(
        label, font_face, font_scale, font_thickness
    )
    
    # Calculate text position (center of key)
    text_x = x + (width - text_width) // 2
    text_y = y + (height + text_height) // 2
    
    # Draw text
    text_color = ui_styles.get_text_color()
    cv2.putText(frame, label, (text_x, text_y), font_face, 
               font_scale, text_color, font_thickness)

if __name__ == "__main__":
    main() 