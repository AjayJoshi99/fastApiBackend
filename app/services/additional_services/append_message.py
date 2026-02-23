from datetime import datetime
from pathlib import Path

class appendMessage: 

    @staticmethod
    def append_message(message: str):
        script_dir = Path(__file__).parent
        file_path = script_dir.parent.parent / "storage" / "system.log"
        with open(file_path, 'a') as file : 
            current_datetime = str(datetime.now())[:22]
            text = current_datetime + "  |  " + message
            file.write(text)
        return {"total_size": 10, "execution_time" : 100} 