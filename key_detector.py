"""
Key detection and press handling for FingerTrack Keyboard
"""

import time
from config import *
from keyboard_layout import keyboard_layout

class KeyDetector:
    def __init__(self):
        self.current_key = None
        self.key_press_start_time = None
        self.last_pressed_key = None
        self.pressed_keys = set()
        self.typed_text = ""
        
        # Key press timing
        self.key_press_delay = KEY_PRESS_DELAY
        self.hover_threshold = HOVER_THRESHOLD
        
        # Gesture tracking
        self.gesture_start_time = None
        self.current_gesture = None
        
    def detect_key_at_position(self, x, y):
        """Detect which key is at the given position"""
        return keyboard_layout.get_key_at_position(x, y)
    
    def update_finger_position(self, finger_position):
        """Update finger position and detect key interactions"""
        if not finger_position:
            self._reset_key_state()
            return None
        
        x, y = finger_position
        key, key_info = self.detect_key_at_position(x, y)
        
        if key != self.current_key:
            # Finger moved to a different key
            self._reset_key_state()
            self.current_key = key
            if key:
                self.key_press_start_time = time.time()
        
        return key, key_info
    
    def check_key_press(self):
        """Check if a key should be pressed based on timing"""
        if not self.current_key or not self.key_press_start_time:
            return None
        
        current_time = time.time()
        time_on_key = current_time - self.key_press_start_time
        
        if time_on_key >= self.key_press_delay:
            # Key press threshold reached
            if self.current_key not in self.pressed_keys:
                self.pressed_keys.add(self.current_key)
                self.last_pressed_key = self.current_key
                return self.current_key
        
        return None
    
    def handle_gesture(self, gesture_type):
        """Handle gesture-based commands"""
        current_time = time.time()
        
        if gesture_type != self.current_gesture:
            self.current_gesture = gesture_type
            self.gesture_start_time = current_time
            return None
        
        if not self.gesture_start_time:
            return None
        
        gesture_duration = current_time - self.gesture_start_time
        
        if gesture_duration >= 1.0:  # Hold gesture for 1 second
            if gesture_type == 'fist':
                return self._handle_clear_text()
            elif gesture_type == 'two_fingers':
                return self._handle_reset_keyboard()
            elif gesture_type == 'thumb_up':
                return self._handle_theme_switch()
        
        return None
    
    def process_key_press(self, key):
        """Process a key press and update typed text"""
        if not key:
            return
        
        if key == 'backspace':
            if self.typed_text:
                self.typed_text = self.typed_text[:-1]
        elif key == 'space':
            self.typed_text += ' '
        elif key == 'enter':
            self.typed_text += '\n'
        elif key == 'tab':
            self.typed_text += '\t'
        elif len(key) == 1:  # Single character key
            if len(self.typed_text) < MAX_TEXT_LENGTH:
                self.typed_text += key
        
        # Reset key state after processing
        self._reset_key_state()
    
    def _reset_key_state(self):
        """Reset current key state"""
        self.current_key = None
        self.key_press_start_time = None
        self.pressed_keys.clear()
    
    def _handle_clear_text(self):
        """Handle clear text gesture"""
        self.typed_text = ""
        self._reset_key_state()
        return "clear_text"
    
    def _handle_reset_keyboard(self):
        """Handle reset keyboard gesture"""
        self._reset_key_state()
        return "reset_keyboard"
    
    def _handle_theme_switch(self):
        """Handle theme switch gesture"""
        return "switch_theme"
    
    def get_typed_text(self):
        """Get current typed text"""
        return self.typed_text
    
    def get_current_key(self):
        """Get currently hovered key"""
        return self.current_key
    
    def get_key_press_progress(self):
        """Get progress towards key press (0.0 to 1.0)"""
        if not self.current_key or not self.key_press_start_time:
            return 0.0
        
        current_time = time.time()
        time_on_key = current_time - self.key_press_start_time
        progress = min(time_on_key / self.key_press_delay, 1.0)
        
        return progress
    
    def is_key_pressed(self, key):
        """Check if a key is currently pressed"""
        return key in self.pressed_keys
    
    def get_last_pressed_key(self):
        """Get the last pressed key"""
        return self.last_pressed_key
    
    def clear_typed_text(self):
        """Clear the typed text"""
        self.typed_text = ""
    
    def set_key_press_delay(self, delay):
        """Set the key press delay"""
        self.key_press_delay = delay 