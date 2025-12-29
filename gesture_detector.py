import mediapipe as mp
import math

class GestureDetector:
    def __init__(self, config):
        self.config = config
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=config.MAX_NUM_HANDS,
            min_detection_confidence=config.MIN_DETECTION_CONFIDENCE,
            min_tracking_confidence=config.MIN_TRACKING_CONFIDENCE
        )
        self.mp_draw = mp.solutions.drawing_utils
        self.gesture_history = []
        
    def calculate_distance(self, p1, p2):
        """Calculate Euclidean distance between two points"""
        return math.sqrt((p1.x - p2.x)**2 + (p1.y - p2.y)**2)
    
    def is_finger_extended(self, landmarks, finger_tip, finger_pip):
        """Check if a finger is extended based on tip and pip positions"""
        return landmarks[finger_tip].y < landmarks[finger_pip].y
    
    def detect_gesture(self, landmarks):
        """Detect gesture from hand landmarks"""
        # Get key points
        thumb_tip = landmarks[4]
        index_tip = landmarks[8]
        middle_tip = landmarks[12]
        ring_tip = landmarks[16]
        pinky_tip = landmarks[20]
        
        thumb_ip = landmarks[3]
        index_pip = landmarks[6]
        middle_pip = landmarks[10]
        ring_pip = landmarks[14]
        pinky_pip = landmarks[18]
        
        wrist = landmarks[0]
        
        # Check which fingers are extended
        thumb_extended = thumb_tip.x < thumb_ip.x if landmarks[4].x < landmarks[17].x else thumb_tip.x > thumb_ip.x
        index_extended = self.is_finger_extended(landmarks, 8, 6)
        middle_extended = self.is_finger_extended(landmarks, 12, 10)
        ring_extended = self.is_finger_extended(landmarks, 16, 14)
        pinky_extended = self.is_finger_extended(landmarks, 20, 18)
        
        fingers_up = sum([index_extended, middle_extended, ring_extended, pinky_extended])
        
        # Gesture Recognition Logic
        
        # Thumbs Up
        if thumb_extended and not any([index_extended, middle_extended, ring_extended, pinky_extended]):
            if thumb_tip.y < wrist.y:
                return "THUMBS UP", 0.95
        
        # Peace Sign (V)
        if index_extended and middle_extended and not ring_extended and not pinky_extended:
            finger_distance = self.calculate_distance(index_tip, middle_tip)
            if finger_distance > 0.1:
                return "PEACE", 0.92
        
        # OK Sign
        thumb_index_dist = self.calculate_distance(thumb_tip, index_tip)
        if thumb_index_dist < 0.05 and middle_extended and ring_extended and pinky_extended:
            return "OK", 0.90
        
        # Fist
        if fingers_up == 0 and not thumb_extended:
            return "FIST", 0.93
        
        # Open Palm
        if fingers_up == 4 and thumb_extended:
            return "PALM", 0.94
        
        # Pointing Up
        if index_extended and not middle_extended and not ring_extended and not pinky_extended:
            return "POINTING", 0.91
        
        return "UNKNOWN", 0.0
    
    def get_stable_gesture(self, current_gesture):
        """Get stable gesture using history to avoid flickering"""
        self.gesture_history.append(current_gesture)
        if len(self.gesture_history) > self.config.GESTURE_HISTORY_SIZE:
            self.gesture_history.pop(0)
        
        if len(self.gesture_history) < self.config.MIN_STABILITY_FRAMES:
            return current_gesture
        
        # Return most common gesture in history
        return max(set(self.gesture_history), key=self.gesture_history.count)
    
    def clear_history(self):
        """Clear gesture history"""
        self.gesture_history.clear()
    
    def process_frame(self, rgb_frame):
        """Process frame and return results"""
        return self.hands.process(rgb_frame)
    
    def draw_landmarks(self, frame, hand_landmarks):
        """Draw hand landmarks on frame"""
        self.mp_draw.draw_landmarks(
            frame,
            hand_landmarks,
            self.mp_hands.HAND_CONNECTIONS,
            self.mp_draw.DrawingSpec(color=(0, 255, 0), thickness=2, circle_radius=2),
            self.mp_draw.DrawingSpec(color=(255, 0, 0), thickness=2)
        )
    
    def close(self):
        """Release resources"""
        self.hands.close()