"""
Keyboard layout configuration for FingerTrack Keyboard
"""

from config import KEY_SIZE, KEY_SPACING, KEYBOARD_X_OFFSET, KEYBOARD_Y_OFFSET

class KeyboardLayout:
    def __init__(self):
        self.keys = {}
        self.special_keys = {}
        self._create_qwerty_layout()
    
    def _create_qwerty_layout(self):
        """Create QWERTY keyboard layout"""
        
        # Row 1: Numbers and symbols
        row1 = ['`', '1', '2', '3', '4', '5', '6', '7', '8', '9', '0', '-', '=', 'backspace']
        self._add_row(row1, 0)
        
        # Row 2: QWERTY
        row2 = ['tab', 'q', 'w', 'e', 'r', 't', 'y', 'u', 'i', 'o', 'p', '[', ']', '\\']
        self._add_row(row2, 1)
        
        # Row 3: ASDFG
        row3 = ['caps', 'a', 's', 'd', 'f', 'g', 'h', 'j', 'k', 'l', ';', "'", 'enter']
        self._add_row(row3, 2)
        
        # Row 4: ZXCVB
        row4 = ['shift', 'z', 'x', 'c', 'v', 'b', 'n', 'm', ',', '.', '/', 'shift']
        self._add_row(row4, 3)
        
        # Row 5: Space bar and controls
        row5 = ['ctrl', 'win', 'alt', 'space', 'alt', 'win', 'menu', 'ctrl']
        self._add_row(row5, 4)
    
    def _add_row(self, keys, row, is_special=False):
        """Add a row of keys to the layout"""
        x_start = KEYBOARD_X_OFFSET
        y = KEYBOARD_Y_OFFSET + row * (KEY_SIZE + KEY_SPACING)
        
        for i, key in enumerate(keys):
            x = x_start + i * (KEY_SIZE + KEY_SPACING)
            
            # Adjust for special keys
            if key == 'backspace':
                x += KEY_SIZE + KEY_SPACING  # Make backspace wider
                width = KEY_SIZE * 2
            elif key == 'tab':
                width = KEY_SIZE * 1.5
            elif key == 'caps':
                width = KEY_SIZE * 1.75
            elif key == 'enter':
                width = KEY_SIZE * 1.75
            elif key == 'shift':
                width = KEY_SIZE * 2.25
            elif key == 'space':
                width = KEY_SIZE * 6
            elif key in ['ctrl', 'win', 'alt', 'menu']:
                width = KEY_SIZE * 1.25
            else:
                width = KEY_SIZE
            
            key_info = {
                'x': int(x),
                'y': int(y),
                'width': int(width),
                'height': KEY_SIZE,
                'label': key,
                'is_special': is_special
            }
            
            # Categorize keys based on their type
            if key in ['backspace', 'tab', 'caps', 'enter', 'shift', 'space', 'ctrl', 'win', 'alt', 'menu']:
                self.special_keys[key] = key_info
            else:
                self.keys[key] = key_info
    
    def get_key_at_position(self, x, y):
        """Get the key at the given position"""
        # Check regular keys first
        for key, info in self.keys.items():
            if (info['x'] <= x <= info['x'] + info['width'] and
                info['y'] <= y <= info['y'] + info['height']):
                return key, info
        
        # Check special keys
        for key, info in self.special_keys.items():
            if (info['x'] <= x <= info['x'] + info['width'] and
                info['y'] <= y <= info['y'] + info['height']):
                return key, info
        
        return None, None
    
    def get_all_keys(self):
        """Get all keys (regular and special)"""
        all_keys = {}
        all_keys.update(self.keys)
        all_keys.update(self.special_keys)
        return all_keys
    
    def get_key_info(self, key):
        """Get information about a specific key"""
        if key in self.keys:
            return self.keys[key]
        elif key in self.special_keys:
            return self.special_keys[key]
        return None

# Create global keyboard layout instance
keyboard_layout = KeyboardLayout() 