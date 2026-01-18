import cv2
import numpy as np
import mss
from ultralytics import YOLO

class ScreenCapture:
    def __init__(self, monitor_idx=1):
        self.sct = mss.mss()
        # Get the monitor configuration.
        # monitor_idx=1 is usually the primary monitor in mss.
        if monitor_idx > len(self.sct.monitors) - 1:
             print(f"Monitor {monitor_idx} not found, defaulting to 1")
             monitor_idx = 1
        self.monitor = self.sct.monitors[monitor_idx]

    def capture(self):
        """Captures the screen and returns a BGR numpy array (OpenCV format)."""
        screenshot = self.sct.grab(self.monitor)
        # Convert to numpy array
        img = np.array(screenshot)
        # MSS returns BGRA, convert to BGR
        img = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
        return img

class Detector:
    def __init__(self, model_path='yolov8n.pt'):
        # Load the model. 'yolov8n.pt' will be downloaded if not present.
        self.model = YOLO(model_path)
    
    def detect(self, frame, conf_threshold=0.5):
        """
        Detects objects in the frame.
        Returns a list of dicts:
        [{'class_id': int, 'class_name': str, 'conf': float, 'bbox': (x1, y1, x2, y2), 'center': (cx, cy)}]
        """
        results = self.model(frame, verbose=False) # Run inference
        detections = []
        
        for r in results:
            boxes = r.boxes
            for box in boxes:
                conf = float(box.conf[0])
                if conf < conf_threshold:
                    continue
                
                cls_id = int(box.cls[0])
                cls_name = self.model.names[cls_id]
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                cx = (x1 + x2) // 2
                cy = (y1 + y2) // 2
                
                detections.append({
                    'class_id': cls_id,
                    'class_name': cls_name,
                    'conf': conf,
                    'bbox': (x1, y1, x2, y2),
                    'center': (cx, cy)
                })
        return detections

if __name__ == "__main__":
    # Simple test
    sc = ScreenCapture()
    det = Detector()
    img = sc.capture()
    print("Capture shape:", img.shape)
    d = det.detect(img)
    print("Detections:", d)
