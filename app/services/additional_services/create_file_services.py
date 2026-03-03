import os
from app.utils.function_logging import log_function

class createFile:
    """ This Class create new file if does not exists"""
    
    @staticmethod
    @log_function
    def create_file():
        if os.path.exists("app/storage/system.log") : 
            return {"message" : "File already exists"}
        
        os.makedirs("app/storage", exist_ok=True)

        with open("app/storage/system.log", 'w') as file : 
            pass 

        return  {"message" : "File created successfully"}
