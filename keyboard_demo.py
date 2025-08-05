"""
Keyboard Demo - No Camera Required
This version demonstrates the keyboard interface without requiring camera access
"""

import cv2
import numpy as np
import time
from config import *
from keyboard_layout import keyboard_layout
from key_detector import KeyDetector
from ui_config import ui_styles

class KeyboardDemo:
    def __init__(self):
        self.key_detector = KeyDetector()
        self.running = False
        self.mouse_position = None
        
        # Performance tracking
        self.fps_counter = 0
        self.fps_start_time = time.time()
        self.current_fps = 0
        
    def mouse_callback(self, event, x, y, flags, param):
        """Mouse callback to simulate finger position"""
        if event == cv2.EVENT_MOUSEMOVE:
            self.mouse_position = (x, y)
        elif event == cv2.EVENT_LBUTTONDOWN:
            # Simulate key press
            key, key_info = keyboard_layout.get_key_at_position(x, y)
            if key:
                self.key_detector.process_key_press(key)
                print(f"Key pressed: {key}")
    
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
            elif self.mouse_position and (x <= self.mouse_position[0] <= x + width and 
                                        y <= self.mouse_position[1] <= y + height):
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
        else:
            # Show placeholder text
            cv2.putText(frame, "Start typing with your mouse!", (20, text_area_y + 30), 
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
        """Draw information panel with FPS and instructions"""
        info_y = WEBCAM_HEIGHT - 120
        
        # Background
        cv2.rectangle(frame, (0, info_y), (WEBCAM_WIDTH, WEBCAM_HEIGHT), 
                     (0, 0, 0, 128), -1)
        
        # FPS
        if SHOW_FPS:
            fps_text = f"FPS: {self.current_fps:.1f}"
            cv2.putText(frame, fps_text, (20, info_y + 30), 
                       ui_styles.font_face, 0.7, (255, 255, 255), 2)
        
        # Instructions
        instructions = [
            "Press 'q' to quit",
            "Click on keys to type",
            "Press 'c' to clear text",
            "Press 't' to switch theme",
            "Press 'd' to toggle dark/light mode"
        ]
        
        for i, instruction in enumerate(instructions):
            x_pos = WEBCAM_WIDTH - 300
            y_pos = info_y + 20 + i * 20
            cv2.putText(frame, instruction, (x_pos, y_pos), 
                       ui_styles.font_face, 0.5, (200, 200, 200), 1)
        
        # Mouse position
        if self.mouse_position:
            mouse_text = f"Mouse: {self.mouse_position}"
            cv2.putText(frame, mouse_text, (20, info_y + 60), 
                       ui_styles.font_face, 0.7, (255, 255, 255), 2)
    
    def update_fps(self):
        """Update FPS counter"""
        self.fps_counter += 1
        current_time = time.time()
        
        if current_time - self.fps_start_time >= 1.0:
            self.current_fps = self.fps_counter
            self.fps_counter = 0
            self.fps_start_time = current_time
    
    def run(self):
        """Main application loop"""
        # Create a blank canvas
        canvas = np.zeros((WEBCAM_HEIGHT, WEBCAM_WIDTH, 3), dtype=np.uint8)
        canvas[:] = ui_styles.get_background_color()
        
        # Create window and set mouse callback
        cv2.namedWindow('FingerTrack Keyboard Demo')
        cv2.setMouseCallback('FingerTrack Keyboard Demo', self.mouse_callback)
        
        self.running = True
        print("🎹 FingerTrack Keyboard Demo started!")
        print("Click on keys to type. Press 'q' to quit.")
        
        while self.running:
            # Create a copy of the canvas
            frame = canvas.copy()
            
            # Draw UI elements
            self.draw_keyboard(frame)
            self.draw_text_area(frame)
            self.draw_info_panel(frame)
            
            # Update FPS
            self.update_fps()
            
            # Display frame
            cv2.imshow('FingerTrack Keyboard Demo', frame)
            
            # Handle key events
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                self.running = False
            elif key == ord('c'):
                self.key_detector.clear_typed_text()
            elif key == ord('t'):
                new_theme = ui_styles.theme.switch_theme()
                print(f"Theme switched to: {new_theme}")
                # Update background color
                canvas[:] = ui_styles.get_background_color()
            elif key == ord('d'):
                # Toggle dark/light mode
                if ui_styles.theme.current_theme == 'dark':
                    ui_styles.theme.set_theme('light')
                    print("Switched to Light Mode")
                else:
                    ui_styles.theme.set_theme('dark')
                    print("Switched to Dark Mode")
                canvas[:] = ui_styles.get_background_color()
        
        self.cleanup()
    
    def cleanup(self):
        """Clean up resources"""
        cv2.destroyAllWindows()
        print("FingerTrack Keyboard Demo closed!")

def main():
    """Main entry point"""
    keyboard = KeyboardDemo()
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