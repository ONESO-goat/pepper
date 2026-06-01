from classroom_logic.classroom import Classrooms
from memory_logic.memory import Memory
from pepper.AI.chatbot import Chatbot
from keys import get_gemini_key
import time
import sys
from prompts.prompts import Prompts 
from pepper.pepper import Pepper



class Setup:
    def __init__(self,force:bool=False) -> None:
        self.example_class = ["jhonny", "julius", "sophie", "rosa", "zoe", "jackie", "andrew"]
        self.force:bool = force
    
    def setup(self, ip:str,ai:str="ollama", set_up_json:bool=False, model_id:str="qwen2.5:3b")->"Pepper|None":
        gem_key = get_gemini_key()
        if ai == "gemini" and not gem_key:
            print("Gemini API key not found. Please set it in the .env file.")
            sys.exit(1)
        try:

            print(f"1. building bot...")
            bot = Chatbot(model=ai, model_id=model_id, api_key=gem_key, mode="genius")

            print(f"2. building memory...")
            memory = Memory()

            print(f"3. building classroom...")
            classrooms = Classrooms(memories=memory)

            print(f"4. building Pepper...")
            pepper = Pepper(
                ip=ip,         
                classrooms=classrooms, 
                memories=memory, 
                chatbot=bot
                )

            # print(f"5. building database...")
            # pepper.build_json()
            print("Structure check")
            m = pepper.memories.memories
            
            print(f"set up process successful: {m['id'] if m else 'memory check failed'}")
            return pepper
        except Exception as ex:
            print(f"ERRORS detected: {ex}")
            input("press ENTER knowledgement on the issue...")
            return None
            
    def ask_yes_no(self,prompt: str) -> bool:
        return input(prompt).strip().lower() in {"y", "yes", "1", "true"}

    def activate_parameters(self, ears:bool, search:bool, save:bool, follow:bool=False)->tuple:
            return (ears, search, save, follow)
        
    def activate(self, all_: bool = False)->tuple:
        if self.force or all_:
            return True, True, True, True
        

        use_ears = self.ask_yes_no("Use ears? (Y/N): ")
        use_search = self.ask_yes_no("Use Google searching? (Y/N): ")
        save_interactions = self.ask_yes_no("Save interactions? (Y/N): ")
        follow = self.ask_yes_no("Follow the user? (Y/N): ")

        return use_ears, use_search, save_interactions, follow

def main(force:bool=False):
    setup = Setup(force=force)
    use_ears_or_not, begin_searches, save_interactions, follow = setup.activate(all_=force)
    
    pepper = setup.setup(ip="172.17.10.113", ai="ollama", model_id="qwen3:0.6b")
    if not pepper:
        print("Pepper failed to build, ending now...")
        sys.exit(1)
    #pepper.add_class(1, list_of_students=class1)
    
    # pepper.wake_up()
    # time.sleep(2.5)
    pepper.tablet_toggle()
    pepper.tablet.set_tablet_page()
    pepper.active(use_ears=use_ears_or_not, search=begin_searches, make_summary=save_interactions, follow=follow)
    

if __name__ == "__main__":
   main(False)