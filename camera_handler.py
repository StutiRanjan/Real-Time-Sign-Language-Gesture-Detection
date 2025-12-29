import cv2

class CameraHandler:
    def __init__(self, config):
        self.config = config
        self.cap = cv2.VideoCapture(config.CAMERA_INDEX)
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, config.FRAME_WIDTH)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, config.FRAME_HEIGHT)
        
    def read_frame(self):
        """Read and flip frame from camera"""
        ret, frame = self.cap.read()
        if ret:
            frame = cv2.flip(frame, 1)
        return ret, frame
    
    def convert_to_rgb(self, frame):
        """Convert BGR frame to RGB"""
        return cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    
    def add_text_overlay(self, frame, text, position=(10, 30)):
        """Add text overlay to frame"""
        cv2.putText(
            frame, 
            text, 
            position,
            cv2.FONT_HERSHEY_SIMPLEX, 
            0.8, 
            (0, 255, 255), 
            2
        )
    
    def release(self):
        """Release camera resources"""
        self.cap.release()