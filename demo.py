"""
Simple Demo - Hand Tracking Test
This script demonstrates basic hand tracking functionality
"""

import cv2
import mediapipe as mp
import numpy as np
from hand_tracker import HandTracker

def main():
    print("🎯 Hand Tracking Demo")
    print("This demo shows basic hand tracking with MediaPipe")
    print("Press 'q' to quit")
    
    # Initialize hand tracker
    hand_tracker = HandTracker()
    
    # Initialize camera
    cap = cv2.VideoCapture(0)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
    
    if not cap.isOpened():
        print("Error: Could not open webcam")
        return
    
    print("Camera initialized successfully!")
    print("Show your hand to the camera...")
    
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Error: Could not read frame")
            break
        
        # Process hand tracking
        hand_detected = hand_tracker.process_frame(frame)
        
        if hand_detected:
            # Get finger positions
            index_pos = hand_tracker.get_index_finger_position()
            thumb_pos = hand_tracker.get_finger_position('thumb')
            middle_pos = hand_tracker.get_finger_position('middle')
            
            # Draw finger tips
            if index_pos:
                hand_tracker.draw_finger_tip(frame, index_pos, (0, 255, 0), 15)
                cv2.putText(frame, "Index", (index_pos[0] + 20, index_pos[1]), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            
            if thumb_pos:
                hand_tracker.draw_finger_tip(frame, thumb_pos, (255, 0, 0), 12)
                cv2.putText(frame, "Thumb", (thumb_pos[0] + 20, thumb_pos[1]), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 0, 0), 2)
            
            if middle_pos:
                hand_tracker.draw_finger_tip(frame, middle_pos, (0, 0, 255), 12)
                cv2.putText(frame, "Middle", (middle_pos[0] + 20, middle_pos[1]), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
            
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
            
            # Status text
            cv2.putText(frame, "Hand Detected", (50, 50), 
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        else:
            cv2.putText(frame, "No Hand Detected", (50, 50), 
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
        
        # Instructions
        cv2.putText(frame, "Press 'q' to quit", (50, frame.shape[0] - 50), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        # Display frame
        cv2.imshow('Hand Tracking Demo', frame)
        
        # Handle key events
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            break
    
    # Cleanup
    cap.release()
    hand_tracker.release()
    cv2.destroyAllWindows()
    print("Demo finished!")

if __name__ == "__main__":
    main() 