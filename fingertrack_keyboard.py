"""
FingerTrack Keyboard - Main Application
AI Virtual Keyboard with Hand Tracking and Finger Typing Detection
"""

import cv2
import numpy as np
import time
from config import *
from keyboard_layout import keyboard_layout
from hand_tracker import HandTracker
from key_detector import KeyDetector
from ui_config import ui_styles

class FingerTrackKeyboard:
    def __init__(self):
        self.hand_tracker = HandTracker()
        self.key_detector = KeyDetector()
        self.cap = None
        self.running = False
        
        # Performance tracking
        self.fps_counter = 0
        self.fps_start_time = time.time()
        self.current_fps = 0
        
    def initialize_camera(self):
        """Initialize webcam"""
        self.cap = cv2.VideoCapture(0)
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, WEBCAM_WIDTH)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, WEBCAM_HEIGHT)
        self.cap.set(cv2.CAP_PROP_FPS, WEBCAM_FPS)
        
        if not self.cap.isOpened():
            print("Error: Could not open webcam")
            return False
        
        return True
    
    def draw_keyboard(self, frame):
        """Draw the virtual keyboard on the frame"""
        all_keys = keyboard_layout.get_all_keys()
        
        for key, key_info in all_keys.items():
            x, y = key_info['x'], key_info['y']
            width, height = key_info['width'], key_info['height']
            label = key_info['label']
            
            # Determine key color based on state
            if self.key_detector.is_key_pressed(key):
                color = ui_styles.get_key_color('press')
            elif key == self.key_detector.get_current_key():
                color = ui_styles.get_key_color('hover')
            elif key_info['is_special']:
                color = ui_styles.get_key_color('special')
            else:
                color = ui_styles.get_key_color('normal')
            
            # Draw key background
            cv2.rectangle(frame, (x, y), (x + width, y + height), color, -1)
            cv2.rectangle(frame, (x, y), (x + width, y + height), 
                         ui_styles.theme.get_color('border'), 2)
            
            # Draw key label
            self._draw_key_label(frame, x, y, width, height, label)
            
            # Draw progress bar for current key
            if key == self.key_detector.get_current_key():
                progress = self.key_detector.get_key_press_progress()
                if progress > 0:
                    progress_width = int(width * progress)
                    progress_color = ui_styles.get_key_color('press')
                    cv2.rectangle(frame, (x, y + height - 5), 
                                 (x + progress_width, y + height), 
                                 progress_color, -1)
    
    def _draw_key_label(self, frame, x, y, width, height, label):
        """Draw key label text"""
        # Determine text size
        font_face = ui_styles.font_face
        font_scale = ui_styles.font_scale
        font_thickness = ui_styles.font_thickness
        
        # Adjust font scale for special keys
        if len(label) > 1:
            font_scale *= 0.7
        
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
    
    def draw_text_area(self, frame):
        """Draw the text display area"""
        # Text area background
        text_area_y = TEXT_AREA_Y_OFFSET
        text_area_height = TEXT_AREA_HEIGHT
        
        cv2.rectangle(frame, (0, 0), (WEBCAM_WIDTH, text_area_height), 
                     ui_styles.get_text_area_color(), -1)
        cv2.rectangle(frame, (0, 0), (WEBCAM_WIDTH, text_area_height), 
                     ui_styles.theme.get_color('border'), 2)
        
        # Draw typed text
        typed_text = self.key_detector.get_typed_text()
        if typed_text:
            # Split text into lines if too long
            lines = self._wrap_text(typed_text, 80)
            
            for i, line in enumerate(lines):
                y_pos = text_area_y + 30 + i * 25
                if y_pos < text_area_height - 10:
                    cv2.putText(frame, line, (20, y_pos), 
                               ui_styles.font_face, 0.8, 
                               ui_styles.get_text_color(), 2)
    
    def _wrap_text(self, text, max_width):
        """Wrap text to fit within max_width characters"""
        words = text.split()
        lines = []
        current_line = ""
        
        for word in words:
            if len(current_line + word) <= max_width:
                current_line += word + " "
            else:
                if current_line:
                    lines.append(current_line.strip())
                current_line = word + " "
        
        if current_line:
            lines.append(current_line.strip())
        
        return lines
    
    def draw_info_panel(self, frame):
        """Draw information panel with FPS and status"""
        info_y = WEBCAM_HEIGHT - 100
        
        # Background
        cv2.rectangle(frame, (0, info_y), (WEBCAM_WIDTH, WEBCAM_HEIGHT), 
                     (0, 0, 0, 128), -1)
        
        # FPS
        if SHOW_FPS:
            fps_text = f"FPS: {self.current_fps:.1f}"
            cv2.putText(frame, fps_text, (20, info_y + 30), 
                       ui_styles.font_face, 0.7, (255, 255, 255), 2)
        
        # Hand status
        hand_status = "Hand Detected" if self.hand_tracker.hand_landmarks else "No Hand"
        cv2.putText(frame, hand_status, (20, info_y + 60), 
                   ui_styles.font_face, 0.7, (255, 255, 255), 2)
        
        # Current key
        current_key = self.key_detector.get_current_key()
        if current_key:
            key_text = f"Key: {current_key}"
            cv2.putText(frame, key_text, (200, info_y + 30), 
                       ui_styles.font_face, 0.7, (255, 255, 255), 2)
        
        # Instructions
        instructions = [
            "Press 'q' to quit",
            "Fist gesture: Clear text",
            "Two fingers: Reset keyboard",
            "Thumb up: Switch theme"
        ]
        
        for i, instruction in enumerate(instructions):
            x_pos = WEBCAM_WIDTH - 300
            y_pos = info_y + 20 + i * 20
            cv2.putText(frame, instruction, (x_pos, y_pos), 
                       ui_styles.font_face, 0.5, (200, 200, 200), 1)
    
    def update_fps(self):
        """Update FPS counter"""
        self.fps_counter += 1
        current_time = time.time()
        
        if current_time - self.fps_start_time >= 1.0:
            self.current_fps = self.fps_counter
            self.fps_counter = 0
            self.fps_start_time = current_time
    
    def process_gestures(self):
        """Process hand gestures"""
        if not self.hand_tracker.hand_landmarks:
            return
        
        # Check for gestures
        if self.hand_tracker.detect_gesture('fist'):
            gesture_result = self.key_detector.handle_gesture('fist')
            if gesture_result == "clear_text":
                print("Text cleared!")
        
        elif self.hand_tracker.detect_gesture('two_fingers'):
            gesture_result = self.key_detector.handle_gesture('two_fingers')
            if gesture_result == "reset_keyboard":
                print("Keyboard reset!")
        
        elif self.hand_tracker.detect_gesture('thumb_up'):
            gesture_result = self.key_detector.handle_gesture('thumb_up')
            if gesture_result == "switch_theme":
                new_theme = ui_styles.theme.switch_theme()
                print(f"Theme switched to: {new_theme}")
    
    def run(self):
        """Main application loop"""
        if not self.initialize_camera():
            return
        
        self.running = True
        print("FingerTrack Keyboard started!")
        print("Press 'q' to quit")
        
        while self.running:
            ret, frame = self.cap.read()
            if not ret:
                print("Error: Could not read frame")
                break
            
            # Process hand tracking
            hand_detected = self.hand_tracker.process_frame(frame)
            
            if hand_detected:
                # Get index finger position
                finger_position = self.hand_tracker.get_index_finger_position()
                
                # Update key detection
                self.key_detector.update_finger_position(finger_position)
                
                # Check for key press
                pressed_key = self.key_detector.check_key_press()
                if pressed_key:
                    self.key_detector.process_key_press(pressed_key)
                    print(f"Key pressed: {pressed_key}")
                
                # Draw finger tip
                self.hand_tracker.draw_finger_tip(frame, finger_position)
                
                # Process gestures
                self.process_gestures()
            
            # Draw UI elements
            self.draw_keyboard(frame)
            self.draw_text_area(frame)
            self.draw_info_panel(frame)
            
            # Update FPS
            self.update_fps()
            
            # Display frame
            cv2.imshow('FingerTrack Keyboard', frame)
            
            # Handle key events
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                self.running = False
            elif key == ord('c'):
                self.key_detector.clear_typed_text()
            elif key == ord('t'):
                new_theme = ui_styles.theme.switch_theme()
                print(f"Theme switched to: {new_theme}")
        
        self.cleanup()
    
    def cleanup(self):
        """Clean up resources"""
        if self.cap:
            self.cap.release()
        self.hand_tracker.release()
        cv2.destroyAllWindows()
        print("FingerTrack Keyboard closed!")

def main():
    """Main entry point"""
    keyboard = FingerTrackKeyboard()
    try:
        keyboard.run()
    except KeyboardInterrupt:
        print("\nInterrupted by user")
        keyboard.cleanup()
    except Exception as e:
        print(f"Error: {e}")
        keyboard.cleanup()

if __name__ == "__main__":
    main() 