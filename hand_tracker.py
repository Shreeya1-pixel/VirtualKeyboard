"""
Hand tracking module using MediaPipe for FingerTrack Keyboard
"""

import cv2
import mediapipe as mp
import numpy as np
from config import *

class HandTracker:
    def __init__(self):
        self.mp_hands = mp.solutions.hands
        self.mp_drawing = mp.solutions.drawing_utils
        self.mp_drawing_styles = mp.solutions.drawing_styles
        
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=MAX_NUM_HANDS,
            min_detection_confidence=HAND_DETECTION_CONFIDENCE,
            min_tracking_confidence=HAND_TRACKING_CONFIDENCE
        )
        
        self.finger_tip_landmarks = {
            'thumb': 4,
            'index': 8,
            'middle': 12,
            'ring': 16,
            'pinky': 20
        }
        
        self.hand_landmarks = None
        self.finger_positions = {}
        
    def process_frame(self, frame):
        """Process frame and detect hand landmarks"""
        # Convert BGR to RGB
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        # Process the frame
        results = self.hands.process(rgb_frame)
        
        if results.multi_hand_landmarks:
            # Get the first hand (assuming single hand tracking)
            hand_landmarks = results.multi_hand_landmarks[0]
            self.hand_landmarks = hand_landmarks
            
            # Get finger tip positions
            self._update_finger_positions(frame, hand_landmarks)
            
            # Draw hand landmarks if enabled
            if SHOW_HAND_LANDMARKS:
                self._draw_hand_landmarks(frame, hand_landmarks)
            
            return True
        else:
            self.hand_landmarks = None
            self.finger_positions = {}
            return False
    
    def _update_finger_positions(self, frame, hand_landmarks):
        """Update finger tip positions"""
        frame_height, frame_width, _ = frame.shape
        
        for finger_name, landmark_id in self.finger_tip_landmarks.items():
            landmark = hand_landmarks.landmark[landmark_id]
            
            # Convert normalized coordinates to pixel coordinates
            x = int(landmark.x * frame_width)
            y = int(landmark.y * frame_height)
            
            self.finger_positions[finger_name] = (x, y)
    
    def _draw_hand_landmarks(self, frame, hand_landmarks):
        """Draw hand landmarks on frame"""
        self.mp_drawing.draw_landmarks(
            frame,
            hand_landmarks,
            self.mp_hands.HAND_CONNECTIONS,
            self.mp_drawing_styles.get_default_hand_landmarks_style(),
            self.mp_drawing_styles.get_default_hand_connections_style()
        )
    
    def get_index_finger_position(self):
        """Get index finger tip position"""
        return self.finger_positions.get('index', None)
    
    def get_finger_position(self, finger_name):
        """Get specific finger tip position"""
        return self.finger_positions.get(finger_name, None)
    
    def draw_finger_tip(self, frame, position, color=(0, 255, 0), radius=10):
        """Draw finger tip indicator"""
        if position and SHOW_FINGER_TIP:
            cv2.circle(frame, position, radius, color, -1)
            cv2.circle(frame, position, radius + 2, (255, 255, 255), 2)
    
    def detect_gesture(self, gesture_type='fist'):
        """Detect specific hand gestures"""
        if not self.hand_landmarks:
            return False
        
        if gesture_type == 'fist':
            return self._detect_fist()
        elif gesture_type == 'two_fingers':
            return self._detect_two_fingers()
        elif gesture_type == 'thumb_up':
            return self._detect_thumb_up()
        
        return False
    
    def _detect_fist(self):
        """Detect fist gesture (all fingers closed)"""
        if not self.hand_landmarks:
            return False
        
        # Check if all fingers are closed (except thumb)
        finger_tips = [8, 12, 16, 20]  # Index, middle, ring, pinky
        finger_mids = [6, 10, 14, 18]  # Middle joints
        
        closed_fingers = 0
        for tip, mid in zip(finger_tips, finger_mids):
            tip_y = self.hand_landmarks.landmark[tip].y
            mid_y = self.hand_landmarks.landmark[mid].y
            
            # Finger is closed if tip is above middle joint
            if tip_y > mid_y:
                closed_fingers += 1
        
        return closed_fingers >= 3  # At least 3 fingers closed
    
    def _detect_two_fingers(self):
        """Detect two-finger gesture (index and middle finger extended)"""
        if not self.hand_landmarks:
            return False
        
        # Check if index and middle fingers are extended
        index_tip = self.hand_landmarks.landmark[8]
        index_mid = self.hand_landmarks.landmark[6]
        middle_tip = self.hand_landmarks.landmark[12]
        middle_mid = self.hand_landmarks.landmark[10]
        
        # Check if both fingers are extended
        index_extended = index_tip.y < index_mid.y
        middle_extended = middle_tip.y < middle_mid.y
        
        return index_extended and middle_extended
    
    def _detect_thumb_up(self):
        """Detect thumb up gesture"""
        if not self.hand_landmarks:
            return False
        
        # Check if thumb is pointing up
        thumb_tip = self.hand_landmarks.landmark[4]
        thumb_ip = self.hand_landmarks.landmark[3]
        
        return thumb_tip.y < thumb_ip.y
    
    def get_hand_confidence(self):
        """Get hand detection confidence"""
        if self.hand_landmarks:
            return 1.0  # MediaPipe doesn't provide confidence per landmark
        return 0.0
    
    def release(self):
        """Release resources"""
        self.hands.close() 