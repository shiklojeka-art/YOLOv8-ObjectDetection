import json
import os
import math

class Brain:
    def __init__(self, storage_path='brain.json'):
        self.storage_path = storage_path
        self.rules = {} # Format: { 'class_name': { 'action': 'click', 'offset': [dx, dy] } }
        self.load()

    def load(self):
        if os.path.exists(self.storage_path):
            try:
                with open(self.storage_path, 'r') as f:
                    self.rules = json.load(f)
                print(f"Brain loaded {len(self.rules)} rules.")
            except Exception as e:
                print(f"Failed to load brain: {e}")
        else:
            print("No existing brain found. Starting fresh.")

    def save(self):
        try:
            with open(self.storage_path, 'w') as f:
                json.dump(self.rules, f, indent=4)
            print("Brain saved.")
        except Exception as e:
            print(f"Failed to save brain: {e}")

    def learn(self, detections, click_x, click_y):
        """
        Associates a click with the nearest object.
        """
        best_dist = float('inf')
        best_obj = None

        for d in detections:
            cx, cy = d['center']
            # Calculate distance from click to object center
            dist = math.hypot(cx - click_x, cy - click_y)
            
            # Simple heuristic: we assume the user clicked ON the object or very close to it.
            # If the click is inside the bbox, it's a strong candidate.
            x1, y1, x2, y2 = d['bbox']
            if x1 <= click_x <= x2 and y1 <= click_y <= y2:
                # Prioritize things we are literally inside
                dist = dist - 1000 # Bonus
            
            if dist < best_dist:
                best_dist = dist
                best_obj = d
        
        if best_obj:
            # Create a rule
            cls_name = best_obj['class_name']
            cx, cy = best_obj['center']
            offset_x = click_x - cx
            offset_y = click_y - cy
            
            self.rules[cls_name] = {
                'action': 'click', # We only support click for now
                'offset': [offset_x, offset_y]
            }
            print(f"Learned: Click {cls_name} at offset ({offset_x}, {offset_y})")
            self.save()
            return True
        return False

    def decide(self, detections):
        """
        Decides an action based on current frame.
        Returns: (target_x, target_y) or None
        """
        # Strategy: Look for high confidence objects that we have rules for.
        # Ideally, pick the closest one to the center of the screen? Or just any?
        # Let's pick the highest confidence one that we know.
        
        best_action = None
        highest_conf = 0
        
        for d in detections:
            cls_name = d['class_name']
            if cls_name in self.rules:
                if d['conf'] > highest_conf:
                    highest_conf = d['conf']
                    rule = self.rules[cls_name]
                    cx, cy = d['center']
                    off_x, off_y = rule['offset']
                    target_x = cx + off_x
                    target_y = cy + off_y
                    best_action = (int(target_x), int(target_y))
        
        return best_action
