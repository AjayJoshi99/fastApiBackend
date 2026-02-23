import os
from app.utils.additional_helper.return_file import get_file_path

class readLog:

    @staticmethod
    def read_log(limit : int):
        log_list = []
        curr = 0
        with open(get_file_path(), "rb") as file:
            try :
                file.seek(-2, 2) 

                while limit > curr:  
                    temp = ""
                    char = file.read(1)

                    while char != b'\n':
                        temp += char.decode('utf-8', errors='ignore')
                        if file.tell() < 2: 
                            break
                        file.seek(-2, 1)
                        char = file.read(1)

                    curr+=1
                    log_list.append(temp[::-1])
                    if file.tell() > 1:
                        file.seek(-2, 1)
                    else:
                        break 
            finally : 
                pass
        
        return {"total_line_returned": curr, "log_list" : log_list}