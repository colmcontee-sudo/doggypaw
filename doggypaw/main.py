import time
import argparse
from controller import DesktopController
from ai_engine import AIEngine

def main():
    parser = argparse.ArgumentParser(description="DoggyPaw - AI Desktop Controller")
    parser.add_argument("--model", type=str, default="gemma:2b", help="Ollama model name to use")
    parser.add_argument("--host", type=str, default="http://localhost:11434", help="Ollama host URL")
    args = parser.parse_args()

    print(f"🐾 Starting DoggyPaw with model {args.model}...")
    
    controller = DesktopController()
    ai = AIEngine(model_name=args.model, host=args.host)
    
    print("Type 'exit' or 'quit' to stop.")
    
    while True:
        try:
            instruction = input("\n[You]: What should DoggyPaw do? ")
            if instruction.lower() in ['exit', 'quit']:
                break
                
            if not instruction.strip():
                continue
                
            print("🐾 DoggyPaw is thinking...")
            action = ai.get_next_action(instruction)
            
            if action:
                controller.execute_action(action)
            else:
                print("🐾 DoggyPaw got confused.")
                
        except KeyboardInterrupt:
            print("\nExiting...")
            break

if __name__ == "__main__":
    main()
