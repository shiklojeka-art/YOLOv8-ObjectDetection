import time
import pyautogui
import threading
from vision import ScreenCapture, Detector
from inputs import InputListener
from brain import Brain

# States
STATE_IDLE = "IDLE"
STATE_TRAIN = "TRAIN"
STATE_PLAY = "PLAY"

class GameBot:
    def __init__(self):
        self.state = STATE_IDLE
        self.running = True
        
        print("Initializing modules...")
        self.vision = ScreenCapture() # Defaults to monitor 1
        self.detector = Detector()    # Defaults to yolov8n.pt
        self.brain = Brain()
        
        # Latest detections shared between loop and input thread
        self.latest_detections = []
        self.lock = threading.Lock()
        
        self.listener = InputListener(
            on_train_start=self.start_train,
            on_play_start=self.start_play,
            on_click=self.on_click
        )

    def start_train(self):
        if self.state == STATE_TRAIN:
            print("Stopping Train. Idle.")
            self.state = STATE_IDLE
        else:
            print(">>> TRAINING MODE ACTIVATED (F1). Click objects to teach me.")
            self.state = STATE_TRAIN

    def start_play(self):
        if self.state == STATE_PLAY:
            print("Stopping Play. Idle.")
            self.state = STATE_IDLE
        else:
            print(">>> PLAY MODE ACTIVATED (F2). Hands off!")
            self.state = STATE_PLAY

    def on_click(self, x, y, button):
        if self.state == STATE_TRAIN:
            # We need the latest detections to associate with this click
            with self.lock:
                current_detections = list(self.latest_detections)
            
            # Since click happens asynchronously, the detections might be slightly stale (few ms),
            # but usually acceptable for slow paced or static objects.
            # Ideally we'd match timestamps, but that's complex.
            self.brain.learn(current_detections, x, y)

    def run(self):
        print("Bot ready. Press F1 to Train, F2 to Play. Ctrl+C to quit.")
        self.listener.start()
        
        try:
            while self.running:
                # 1. Capture & Detect
                frame = self.vision.capture()
                detections = self.detector.detect(frame)
                
                with self.lock:
                    self.latest_detections = detections
                
                # 2. Act (if Playing)
                if self.state == STATE_PLAY:
                    target = self.brain.decide(detections)
                    if target:
                        tx, ty = target
                        print(f"Action: Moving to {tx}, {ty}")
                        pyautogui.moveTo(tx, ty, duration=0.1)
                        pyautogui.click()
                        # Cool down to avoid spamming clicks on the same frame
                        # or until obj disappears. 
                        # Ideally execute action then wait a bit.
                        time.sleep(0.5) 
                
                # Small sleep to yield CPU
                time.sleep(0.01)
                
        except KeyboardInterrupt:
            print("Exiting...")
        finally:
            self.listener.stop()

if __name__ == "__main__":
    bot = GameBot()
    bot.run()
