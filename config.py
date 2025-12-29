class Config:
    # Window settings
    WINDOW_TITLE = "Real-Time Sign Language Detector"
    WINDOW_BG_COLOR = '#1e1e2e'
    
    # Camera settings
    CAMERA_INDEX = 0
    FRAME_WIDTH = 640
    FRAME_HEIGHT = 480
    
    # MediaPipe settings
    MAX_NUM_HANDS = 1
    MIN_DETECTION_CONFIDENCE = 0.7
    MIN_TRACKING_CONFIDENCE = 0.5
    
    # Gesture detection settings
    GESTURE_HISTORY_SIZE = 5
    MIN_STABILITY_FRAMES = 3
    
    # UI Colors
    COLORS = {
        'bg_primary': '#1e1e2e',
        'bg_secondary': '#313244',
        'text_primary': '#cdd6f4',
        'text_accent': '#f38ba8',
        'text_success': '#a6e3a1',
        'text_info': '#89b4fa',
        'text_warning': '#f9e2af',
        'button_bg': '#f38ba8',
        'button_hover': '#eba0ac'
    }
    
    # Supported gestures
    GESTURES = [
        "👍 Thumbs Up",
        "✌️ Peace (V)",
        "👌 OK Sign",
        "✊ Fist",
        "🖐️ Open Palm",
        "☝️ Pointing Up"
    ]