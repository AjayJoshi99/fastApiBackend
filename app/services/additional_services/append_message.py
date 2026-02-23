from datetime import datetime
from app.utils.additional_helper.execution_decorator import execution_time
from app.utils.additional_helper.return_file import get_file

class appendMessage: 

    @staticmethod
    @execution_time
    def append_message(message: str):
        file_generator = get_file()
        file = next(file_generator)
        try :  
            current_datetime = str(datetime.now())[:22]
            text = current_datetime + "  |  " + message + "\n"
            file.writelines(text)
        finally : 
            pass
        