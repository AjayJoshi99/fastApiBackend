import os

class createFile:
    
    @staticmethod
    def create_file():
        if os.path.exists("app/storage/system.log") : 
            return {"message" : "File already exists"}
        
        os.mkdir("app/storage")

        with open("app/storage/system.log", 'w') as file : 
            pass 

        return  {"message" : "File created successfully"}
