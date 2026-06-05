from pynput.keyboard import Controller as KeyboardController, Key
from pynput.mouse import Controller as MouseController, Button
import time

class DesktopController:
    def __init__(self):
        self.keyboard = KeyboardController()
        self.mouse = MouseController()
        
        self.key_map = {
            "space": Key.space,
            "enter": Key.enter,
            "shift": Key.shift,
            "ctrl": Key.ctrl,
            "alt": Key.alt,
            "esc": Key.esc,
            "tab": Key.tab,
            "up": Key.up,
            "down": Key.down,
            "left": Key.left,
            "right": Key.right,
            "w": "w", "a": "a", "s": "s", "d": "d"
        }

    def execute_action(self, action_dict):
        """
        Expects a dictionary like:
        {"action": "keypress", "key": "w"}
        {"action": "click", "button": "left"}
        {"action": "move", "x": 100, "y": 100}
        """
        action = action_dict.get("action")
        
        try:
            if action == "keypress":
                key_name = action_dict.get("key", "").lower()
                key = self.key_map.get(key_name, key_name)
                self.keyboard.press(key)
                time.sleep(0.1)
                self.keyboard.release(key)
                print(f"[Controller] Pressed key: {key_name}")
                
            elif action == "click":
                button_name = action_dict.get("button", "left").lower()
                button = Button.right if button_name == "right" else Button.left
                self.mouse.click(button, 1)
                print(f"[Controller] Clicked {button_name} mouse button")
                
            elif action == "move":
                x = action_dict.get("x", 0)
                y = action_dict.get("y", 0)
                self.mouse.position = (x, y)
                print(f"[Controller] Moved mouse to ({x}, {y})")
                
            else:
                print(f"[Controller] Unknown action: {action}")
        except Exception as e:
            print(f"[Controller] Error executing action: {e}")
