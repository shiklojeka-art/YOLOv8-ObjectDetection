from pynput import keyboard, mouse
import threading
import time

class InputListener:
    def __init__(self, on_train_start=None, on_play_start=None, on_click=None):
        self.on_train_start = on_train_start
        self.on_play_start = on_play_start
        self.on_click = on_click
        
        self.keyboard_listener = None
        self.mouse_listener = None
        
        self.running = False

    def start(self):
        self.running = True
        
        # Keyboard listener
        self.keyboard_listener = keyboard.Listener(on_press=self._on_key_press)
        self.keyboard_listener.start()
        
        # Mouse listener
        self.mouse_listener = mouse.Listener(on_click=self._on_mouse_click)
        self.mouse_listener.start()

    def stop(self):
        self.running = False
        if self.keyboard_listener:
            self.keyboard_listener.stop()
        if self.mouse_listener:
            self.mouse_listener.stop()

    def _on_key_press(self, key):
        try:
            if key == keyboard.Key.f1:
                if self.on_train_start:
                    self.on_train_start()
            elif key == keyboard.Key.f2:
                if self.on_play_start:
                    self.on_play_start()
        except AttributeError:
            pass

    def _on_mouse_click(self, x, y, button, pressed):
        if pressed and self.on_click:
            # We only care about left clicks for now? Or all clicks.
            # Passing all clicks to the handler.
            self.on_click(x, y, button)

if __name__ == "__main__":
    def train(): print("Train mode!")
    def play(): print("Play mode!")
    def click(x, y, btn): print(f"Clicked {btn} at {x}, {y}")
    
    listener = InputListener(on_train_start=train, on_play_start=play, on_click=click)
    listener.start()
    print("Listening... Press F1/F2 or Click. Ctrl+C to stop.")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        listener.stop()
