import tkinter as tk
from PIL import Image, ImageTk
import cv2

class UIManager:
    def __init__(self, window, config):
        self.window = window
        self.config = config
        self.setup_window()
        self.create_widgets()
        
    def setup_window(self):
        """Setup main window properties"""
        self.window.title(self.config.WINDOW_TITLE)
        self.window.configure(bg=self.config.WINDOW_BG_COLOR)
        
    def create_widgets(self):
        """Create all UI widgets"""
        self._create_title()
        self._create_main_frame()
        self._create_video_section()
        self._create_info_panel()
        self._create_exit_button()
        
    def _create_title(self):
        """Create title label"""
        title = tk.Label(
            self.window, 
            text="🤟 Sign Language Detector", 
            font=("Arial", 24, "bold"),
            bg=self.config.COLORS['bg_primary'],
            fg=self.config.COLORS['text_primary']
        )
        title.pack(pady=10)
        
    def _create_main_frame(self):
        """Create main container frame"""
        self.main_frame = tk.Frame(self.window, bg=self.config.COLORS['bg_primary'])
        self.main_frame.pack(padx=20, pady=10)
        
    def _create_video_section(self):
        """Create video display section"""
        video_frame = tk.Frame(
            self.main_frame, 
            bg=self.config.COLORS['bg_secondary'], 
            relief=tk.RAISED, 
            borderwidth=3
        )
        video_frame.pack(side=tk.LEFT, padx=10)
        
        self.video_label = tk.Label(video_frame, bg=self.config.COLORS['bg_secondary'])
        self.video_label.pack(padx=5, pady=5)
        
    def _create_info_panel(self):
        """Create information panel with gesture display"""
        info_frame = tk.Frame(
            self.main_frame, 
            bg=self.config.COLORS['bg_secondary'], 
            relief=tk.RAISED, 
            borderwidth=3
        )
        info_frame.pack(side=tk.LEFT, padx=10, fill=tk.BOTH, expand=True)
        
        # Gesture title
        gesture_title = tk.Label(
            info_frame,
            text="Detected Gesture",
            font=("Arial", 16, "bold"),
            bg=self.config.COLORS['bg_secondary'],
            fg=self.config.COLORS['text_accent']
        )
        gesture_title.pack(pady=(20, 10))
        
        # Gesture display
        self.gesture_label = tk.Label(
            info_frame,
            text="None",
            font=("Arial", 48, "bold"),
            bg=self.config.COLORS['bg_secondary'],
            fg=self.config.COLORS['text_success'],
            width=8,
            height=2,
            relief=tk.SUNKEN,
            borderwidth=2
        )
        self.gesture_label.pack(pady=10)
        
        # Confidence display
        self.confidence_label = tk.Label(
            info_frame,
            text="Confidence: --",
            font=("Arial", 14),
            bg=self.config.COLORS['bg_secondary'],
            fg=self.config.COLORS['text_info']
        )
        self.confidence_label.pack(pady=10)
        
        # Gesture guide
        self._create_gesture_guide(info_frame)
        
    def _create_gesture_guide(self, parent):
        """Create gesture guide section"""
        guide_title = tk.Label(
            parent,
            text="Supported Gestures",
            font=("Arial", 14, "bold"),
            bg=self.config.COLORS['bg_secondary'],
            fg=self.config.COLORS['text_warning']
        )
        guide_title.pack(pady=(20, 10))
        
        for gesture in self.config.GESTURES:
            label = tk.Label(
                parent,
                text=gesture,
                font=("Arial", 11),
                bg=self.config.COLORS['bg_secondary'],
                fg=self.config.COLORS['text_primary'],
                anchor='w'
            )
            label.pack(pady=2, padx=20, fill=tk.X)
            
    def _create_exit_button(self):
        """Create exit button"""
        self.exit_btn = tk.Button(
            self.window,
            text="Exit",
            font=("Arial", 12, "bold"),
            bg=self.config.COLORS['button_bg'],
            fg=self.config.COLORS['bg_primary'],
            activebackground=self.config.COLORS['button_hover'],
            cursor='hand2',
            padx=30,
            pady=10
        )
        self.exit_btn.pack(pady=20)
        
    def update_video(self, frame):
        """Update video display with new frame"""
        img = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        imgtk = ImageTk.PhotoImage(image=img)
        self.video_label.imgtk = imgtk
        self.video_label.configure(image=imgtk)
        
    def update_gesture_display(self, gesture_text, confidence):
        """Update gesture and confidence display"""
        display_text = gesture_text if gesture_text != "UNKNOWN" else "?"
        self.gesture_label.config(text=display_text)
        
        if confidence > 0:
            self.confidence_label.config(text=f"Confidence: {confidence*100:.1f}%")
        else:
            self.confidence_label.config(text="Confidence: --")
        
        # Update color based on detection
        if gesture_text not in ["None", "UNKNOWN"]:
            self.gesture_label.config(fg=self.config.COLORS['text_success'])
        else:
            self.gesture_label.config(fg=self.config.COLORS['text_accent'])
            
    def set_exit_command(self, command):
        """Set exit button command"""
        self.exit_btn.config(command=command)