import threading
from datetime import datetime
from app.utils.additional_helper.return_file import get_file


class threadingHelper:

    @classmethod
    def write_message(cls, message):
        file_generator = get_file()
        file = next(file_generator)
        try :  
            current_datetime = str(datetime.now())[:22]
            text = current_datetime + "  |  " + message + "  |  " + str(threading.get_ident()) + "\n"
            file.writelines(text)

            return threading.get_ident()
        finally : 
            pass