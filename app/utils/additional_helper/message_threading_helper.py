import threading
from datetime import datetime
from app.utils.additional_helper.return_file import get_file


class threadingHelper:
    """This is helper class for multithreading. this class helps thread to append message in log file"""

    @classmethod
    def write_message(cls, message):
        file_generator = get_file()
        file = next(file_generator)
        try :  
            current_datetime = str(datetime.now())[:22]
            text = current_datetime + "  |  " + message + "  |  " + "Thread id : " + str(threading.get_ident()) + "\n"
            file.writelines(text)

            return threading.get_ident()
        finally : 
            pass