from classroom_logic.classroom import Classrooms
from memory_logic.memory import Memory
from pepper.AI.chatbot import Chatbot
from keys import get_gemini_key
import time
import sys
from prompts.prompts import Prompts 
from pepper.pepper import Pepper



class Setup:
    def __init__(self,force:bool|str=False) -> None:
        self.example_class = ["jhonny", "julius", "sophie", "rosa", "zoe", "jackie", "andrew"]
        self.force:bool|str = force
    
    def setup(self, ip:str,
              ai:str="ollama", 
              set_up_json:bool=False, 
              model_id:str="qwen2.5:3b",
              chat_level:int=2)->"Pepper|None":
        gem_key = get_gemini_key()
        if ai == "gemini" and not gem_key:
            print("Gemini API key not found. Please set it in the .env file.")
            sys.exit(1)
        try:

            print(f"\n1. building bot...")
            bot = Chatbot(model=ai, model_id=model_id, api_key=gem_key, mode="genius")

            print(f"\n2. building memory...")
            memory = Memory()

            print(f"\n3. building classroom...")
            classrooms = Classrooms(memories=memory)

            print(f"\n4. building Pepper...")
            pepper = Pepper(
                ip=ip,         
                classrooms=classrooms, 
                memories=memory, 
                chatbot=bot,
                chat_level=chat_level
                )

            # print(f"5. building database...")
            # pepper.build_json()
            print("Structure check")
            m = pepper.memories.memories
            
            print(f"\nset up process successful: {m['id'] if m else 'memory check failed'}")
            return pepper
        
        except Exception as ex:
            print(f"\nERRORS detected: {ex}")
            input("press ENTER knowledgement on the issue...")
            return None
            
    def ask_yes_no(self,prompt: str) -> bool:
        return input(prompt).strip().lower() in {"y", "yes", "1", "true"}

    def activate_parameters(self, ears:bool, search:bool, save:bool, follow:bool=False)->tuple:
            return (ears, search, save, follow)
        
    def activate(self)->tuple:
        if self.force == "all" or self.force == True:
            return True, True, True
        
        if self.force == "none":
            return False, False, False
        if self.force == "ears":
            return True, False, False
        use_ears = self.ask_yes_no("Use ears? (Y/N): ")
        use_search = self.ask_yes_no("Use Google searching? (Y/N): ")
        save_interactions = self.ask_yes_no("Save interactions? (Y/N): ")


        return use_ears, use_search, save_interactions

def main(force:str|bool="none",chat_level:int=2):
    setup = Setup(force=force)
    use_ears_or_not, begin_searches, save_interactions = setup.activate()
    
    pepper = setup.setup(ip="172.17.10.113", ai="ollama", model_id="qwen3:0.6b", chat_level=chat_level)
    if not pepper:
        print("Pepper failed to build, ending now...")
        sys.exit(1)
    #pepper.add_class(1, list_of_students=class1)
    
    # pepper.wake_up()
    # time.sleep(2.5)
    pepper.tablet_toggle()
    pepper.tablet.display_face_on_tablet()
    pepper.active(use_ears=use_ears_or_not, search=begin_searches, make_summary=save_interactions, follow=False)
    

if __name__ == "__main__":
   main(force="", chat_level=2)