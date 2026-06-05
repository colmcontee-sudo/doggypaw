import requests
import json

class AIEngine:
    def __init__(self, model_name="gemma:2b", host="http://localhost:11434"):
        self.model_name = model_name
        self.host = host
        self.api_url = f"{self.host}/api/generate"
        
        self.system_prompt = (
            "You are DoggyPaw, an AI agent controlling a desktop. "
            "You will be given a task. Output ONLY valid JSON containing the exact action to take. "
            "Allowed actions: "
            "1. {\"action\": \"keypress\", \"key\": \"w\"} (keys: w, a, s, d, space, enter, up, down, etc.)\n"
            "2. {\"action\": \"click\", \"button\": \"left\"}\n"
            "3. {\"action\": \"move\", \"x\": 500, \"y\": 500}\n"
            "Do not include any other text or markdown formatting."
        )

    def get_next_action(self, user_instruction):
        payload = {
            "model": self.model_name,
            "prompt": f"{self.system_prompt}\n\nTask: {user_instruction}\n\nJSON Output:",
            "stream": False,
            "format": "json"
        }
        
        try:
            response = requests.post(self.api_url, json=payload, timeout=30)
            response.raise_for_status()
            
            result = response.json()
            response_text = result.get("response", "{}")
            
            # Parse JSON
            action_dict = json.loads(response_text)
            return action_dict
            
        except json.JSONDecodeError:
            print("[AI Engine] Failed to parse JSON from model response.")
            return None
        except requests.exceptions.RequestException as e:
            print(f"[AI Engine] Error communicating with Ollama: {e}")
            return None
