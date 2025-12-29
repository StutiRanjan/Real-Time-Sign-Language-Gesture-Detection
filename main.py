import tkinter as tk
from config import Config
from gesture_detector import GestureDetector
from camera_handler import CameraHandler
from ui_manager import UIManager

class SignLanguageDetectorApp:
    def __init__(self):
        self.config = Config()
        self.window = tk.Tk()
        
        # Initialize components
        self.ui_manager = UIManager(self.window, self.config)
        self.camera = CameraHandler(self.config)
        self.detector = GestureDetector(self.config)
        
        # Set exit handler
        self.ui_manager.set_exit_command(self.close)
        self.window.protocol("WM_DELETE_WINDOW", self.close)
        
        # State
        self.is_running = True
        
        # Start processing
        self.process_frame()
        
    def process_frame(self):
        """Main processing loop"""
        if not self.is_running:
            return
        
        # Read frame
        ret, frame = self.camera.read_frame()
        if not ret:
            self.window.after(10, self.process_frame)
            return
        
        # Convert to RGB for processing
        rgb_frame = self.camera.convert_to_rgb(frame)
        
        # Detect hands
        results = self.detector.process_frame(rgb_frame)
        
        gesture_text = "None"
        confidence = 0.0
        
        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                # Draw landmarks
                self.detector.draw_landmarks(frame, hand_landmarks)
                
                # Detect gesture
                gesture, conf = self.detector.detect_gesture(hand_landmarks.landmark)
                gesture_text = self.detector.get_stable_gesture(gesture)
                confidence = conf
        else:
            self.detector.clear_history()
        
        # Add text overlay
        self.camera.add_text_overlay(frame, f"Gesture: {gesture_text}")
        
        # Update UI
        self.ui_manager.update_video(frame)
        self.ui_manager.update_gesture_display(gesture_text, confidence)
        
        # Schedule next frame
        self.window.after(10, self.process_frame)
    
    def close(self):
        """Clean up and close application"""
        self.is_running = False
        self.camera.release()
        self.detector.close()
        self.window.quit()
        self.window.destroy()
    
    def run(self):
        """Start the application"""
        self.window.mainloop()

if __name__ == "__main__":
    app = SignLanguageDetectorApp()
    app.run()