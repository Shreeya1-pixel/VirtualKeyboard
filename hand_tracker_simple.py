"""
Simplified Hand Tracker - No MediaPipe Required
This is a placeholder implementation for when MediaPipe is not available
"""

import cv2
import numpy as np
from config import *

class SimpleHandTracker:
    def __init__(self):
        self.hand_landmarks = None
        self.finger_positions = {}
        
        # Simple hand detection using color and contour detection
        self.lower_skin = np.array([0, 20, 70], dtype=np.uint8)
        self.upper_skin = np.array([20, 255, 255], dtype=np.uint8)
        
    def process_frame(self, frame):
        """Process frame and detect hand using simple color detection"""
        # Convert to HSV for better skin detection
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        
        # Create mask for skin color
        mask = cv2.inRange(hsv, self.lower_skin, self.upper_skin)
        
        # Find contours
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        if contours:
            # Get the largest contour (assumed to be hand)
            largest_contour = max(contours, key=cv2.contourArea)
            
            # Get bounding rectangle
            x, y, w, h = cv2.boundingRect(largest_contour)
            
            # Simple finger tip estimation (top of the hand)
            finger_tip = (x + w // 2, y)
            
            # Update finger positions
            self.finger_positions = {
                'index': finger_tip,
                'thumb': (x, y + h // 2),
                'middle': (x + w // 4, y),
                'ring': (x + 3 * w // 4, y),
                'pinky': (x + w, y + h // 2)
            }
            
            # Draw hand detection
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            cv2.circle(frame, finger_tip, 10, (0, 255, 0), -1)
            
            return True
        else:
            self.finger_positions = {}
            return False
    
    def get_index_finger_position(self):
        """Get index finger tip position"""
        return self.finger_positions.get('index', None)
    
    def get_finger_position(self, finger_name):
        """Get specific finger tip position"""
        return self.finger_positions.get(finger_name, None)
    
    def draw_finger_tip(self, frame, position, color=(0, 255, 0), radius=10):
        """Draw finger tip indicator"""
        if position:
            cv2.circle(frame, position, radius, color, -1)
            cv2.circle(frame, position, radius + 2, (255, 255, 255), 2)
    
    def detect_gesture(self, gesture_type='fist'):
        """Simple gesture detection (placeholder)"""
        # This is a simplified implementation
        # In a real application, you would use more sophisticated gesture recognition
        return False
    
    def get_hand_confidence(self):
        """Get hand detection confidence"""
        if self.finger_positions:
            return 0.5  # Simplified confidence
        return 0.0
    
    def release(self):
        """Release resources"""
        pass

# Alias for compatibility
HandTracker = SimpleHandTracker 