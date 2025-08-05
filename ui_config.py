"""
UI configuration and styling for FingerTrack Keyboard
"""

import cv2
from config import *

class UITheme:
    def __init__(self):
        self.themes = {
            'dark': {
                'background': (0, 0, 0),
                'key_normal': (50, 50, 50),
                'key_hover': (100, 100, 200),
                'key_press': (200, 100, 100),
                'key_special': (80, 80, 80),
                'text': (255, 255, 255),
                'text_area': (20, 20, 20),
                'border': (100, 100, 100)
            },
            'light': {
                'background': (255, 255, 255),
                'key_normal': (200, 200, 200),
                'key_hover': (150, 150, 255),
                'key_press': (255, 150, 150),
                'key_special': (180, 180, 180),
                'text': (0, 0, 0),
                'text_area': (240, 240, 240),
                'border': (100, 100, 100)
            },
            'blue': {
                'background': (20, 30, 50),
                'key_normal': (40, 60, 80),
                'key_hover': (80, 120, 200),
                'key_press': (200, 120, 80),
                'key_special': (60, 80, 100),
                'text': (255, 255, 255),
                'text_area': (30, 40, 60),
                'border': (100, 150, 200)
            }
        }
        self.current_theme = 'dark'
    
    def get_color(self, color_name):
        """Get color for current theme"""
        return self.themes[self.current_theme][color_name]
    
    def switch_theme(self):
        """Switch to next theme"""
        themes = list(self.themes.keys())
        current_index = themes.index(self.current_theme)
        next_index = (current_index + 1) % len(themes)
        self.current_theme = themes[next_index]
        return self.current_theme
    
    def set_theme(self, theme_name):
        """Set specific theme"""
        if theme_name in self.themes:
            self.current_theme = theme_name

class UIStyles:
    def __init__(self):
        self.theme = UITheme()
        
        # Font settings
        self.font_face = cv2.FONT_HERSHEY_SIMPLEX
        self.font_scale = FONT_SCALE
        self.font_thickness = FONT_THICKNESS
        
        # Animation settings
        self.animation_speed = 0.1
        self.glow_intensity = 0.3
        
        # Key styling
        self.key_radius = 5
        self.key_border_width = 2
        
        # Text area styling
        self.text_area_padding = 20
        self.text_line_height = 30
        
    def get_key_color(self, state='normal'):
        """Get key color based on state"""
        if state == 'hover':
            return self.theme.get_color('key_hover')
        elif state == 'press':
            return self.theme.get_color('key_press')
        elif state == 'special':
            return self.theme.get_color('key_special')
        else:
            return self.theme.get_color('key_normal')
    
    def get_text_color(self):
        """Get text color"""
        return self.theme.get_color('text')
    
    def get_background_color(self):
        """Get background color"""
        return self.theme.get_color('background')
    
    def get_text_area_color(self):
        """Get text area background color"""
        return self.theme.get_color('text_area')

# Global UI instance
ui_styles = UIStyles() 