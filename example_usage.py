"""
Example Usage - FingerTrack Keyboard
This script demonstrates how to use the FingerTrack Keyboard components
"""

import cv2
import time
from config import *
from keyboard_layout import keyboard_layout
from hand_tracker import HandTracker
from key_detector import KeyDetector
from ui_config import ui_styles

def example_basic_hand_tracking():
    """Example 1: Basic hand tracking"""
    print("Example 1: Basic Hand Tracking")
    print("This example shows how to track hand landmarks")
    
    hand_tracker = HandTracker()
    cap = cv2.VideoCapture(0)
    
    print("Show your hand to the camera. Press 'q' to quit.")
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        # Process hand tracking
        hand_detected = hand_tracker.process_frame(frame)
        
        if hand_detected:
            # Get finger positions
            index_pos = hand_tracker.get_index_finger_position()
            if index_pos:
                # Draw finger tip
                hand_tracker.draw_finger_tip(frame, index_pos, (0, 255, 0), 15)
                
                # Display coordinates
                cv2.putText(frame, f"Index: {index_pos}", (10, 30), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        cv2.imshow('Basic Hand Tracking', frame)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    hand_tracker.release()
    cv2.destroyAllWindows()

def example_keyboard_layout():
    """Example 2: Keyboard layout visualization"""
    print("\nExample 2: Keyboard Layout")
    print("This example shows the keyboard layout")
    
    # Create a blank canvas
    canvas = np.zeros((720, 1280, 3), dtype=np.uint8)
    canvas[:] = ui_styles.get_background_color()
    
    # Draw all keys
    all_keys = keyboard_layout.get_all_keys()
    
    for key, key_info in all_keys.items():
        x, y = key_info['x'], key_info['y']
        width, height = key_info['width'], key_info['height']
        label = key_info['label']
        
        # Draw key
        color = ui_styles.get_key_color('normal')
        cv2.rectangle(canvas, (x, y), (x + width, y + height), color, -1)
        cv2.rectangle(canvas, (x, y), (x + width, y + height), 
                     ui_styles.theme.get_color('border'), 2)
        
        # Draw label
        font_face = ui_styles.font_face
        font_scale = ui_styles.font_scale if len(label) == 1 else ui_styles.font_scale * 0.7
        font_thickness = ui_styles.font_thickness
        
        (text_width, text_height), _ = cv2.getTextSize(label, font_face, font_scale, font_thickness)
        text_x = x + (width - text_width) // 2
        text_y = y + (height + text_height) // 2
        
        cv2.putText(canvas, label, (text_x, text_y), font_face, 
                   font_scale, ui_styles.get_text_color(), font_thickness)
    
    # Display
    cv2.imshow('Keyboard Layout', canvas)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

def example_key_detection():
    """Example 3: Key detection with mouse simulation"""
    print("\nExample 3: Key Detection (Mouse Simulation)")
    print("Click on keys to simulate finger position")
    
    def mouse_callback(event, x, y, flags, param):
        if event == cv2.EVENT_LBUTTONDOWN:
            # Simulate finger position
            key, key_info = keyboard_layout.get_key_at_position(x, y)
            if key:
                print(f"Key detected: {key}")
                # Highlight the key
                param['current_key'] = key
                param['key_info'] = key_info
    
    # Create window and set mouse callback
    canvas = np.zeros((720, 1280, 3), dtype=np.uint8)
    cv2.namedWindow('Key Detection')
    cv2.setMouseCallback('Key Detection', mouse_callback, {'current_key': None, 'key_info': None})
    
    print("Click on keys to see detection. Press 'q' to quit.")
    
    while True:
        # Reset canvas
        canvas[:] = ui_styles.get_background_color()
        
        # Draw keyboard
        all_keys = keyboard_layout.get_all_keys()
        for key, key_info in all_keys.items():
            x, y = key_info['x'], key_info['y']
            width, height = key_info['width'], key_info['height']
            label = key_info['label']
            
            # Highlight current key
            if key == cv2.getWindowProperty('Key Detection', cv2.WND_PROP_VISIBLE):
                color = ui_styles.get_key_color('hover')
            else:
                color = ui_styles.get_key_color('normal')
            
            cv2.rectangle(canvas, (x, y), (x + width, y + height), color, -1)
            cv2.rectangle(canvas, (x, y), (x + width, y + height), 
                         ui_styles.theme.get_color('border'), 2)
            
            # Draw label
            font_face = ui_styles.font_face
            font_scale = ui_styles.font_scale if len(label) == 1 else ui_styles.font_scale * 0.7
            font_thickness = ui_styles.font_thickness
            
            (text_width, text_height), _ = cv2.getTextSize(label, font_face, font_scale, font_thickness)
            text_x = x + (width - text_width) // 2
            text_y = y + (height + text_height) // 2
            
            cv2.putText(canvas, label, (text_x, text_y), font_face, 
                       font_scale, ui_styles.get_text_color(), font_thickness)
        
        cv2.imshow('Key Detection', canvas)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cv2.destroyAllWindows()

def example_gesture_detection():
    """Example 4: Gesture detection"""
    print("\nExample 4: Gesture Detection")
    print("Try different hand gestures:")
    print("- Fist: Clear text")
    print("- Two fingers: Reset")
    print("- Thumb up: Switch theme")
    
    hand_tracker = HandTracker()
    cap = cv2.VideoCapture(0)
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        # Process hand tracking
        hand_detected = hand_tracker.process_frame(frame)
        
        if hand_detected:
            # Check gestures
            if hand_tracker.detect_gesture('fist'):
                cv2.putText(frame, "FIST DETECTED", (50, 100), 
                           cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 3)
            
            if hand_tracker.detect_gesture('two_fingers'):
                cv2.putText(frame, "TWO FINGERS", (50, 150), 
                           cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 3)
            
            if hand_tracker.detect_gesture('thumb_up'):
                cv2.putText(frame, "THUMB UP", (50, 200), 
                           cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 255), 3)
        
        cv2.imshow('Gesture Detection', frame)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    hand_tracker.release()
    cv2.destroyAllWindows()

def main():
    """Main example function"""
    print("🎹 FingerTrack Keyboard - Example Usage")
    print("=" * 50)
    
    examples = [
        ("Basic Hand Tracking", example_basic_hand_tracking),
        ("Keyboard Layout", example_keyboard_layout),
        ("Key Detection", example_key_detection),
        ("Gesture Detection", example_gesture_detection)
    ]
    
    while True:
        print("\nChoose an example to run:")
        for i, (name, _) in enumerate(examples, 1):
            print(f"{i}. {name}")
        print("0. Exit")
        
        try:
            choice = int(input("\nEnter your choice (0-4): "))
            
            if choice == 0:
                print("Goodbye!")
                break
            elif 1 <= choice <= len(examples):
                name, func = examples[choice - 1]
                print(f"\nRunning: {name}")
                func()
            else:
                print("Invalid choice. Please try again.")
        
        except ValueError:
            print("Please enter a valid number.")
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break

if __name__ == "__main__":
    import numpy as np
    main() 