import time
import os
from pathlib import Path
from .return_file import get_file_path

def execution_time(func):
    def wrapper(message: str):
        start = time.perf_counter()
        func(message)
        finish = time.perf_counter()

        file_path = get_file_path()
        size = os.path.getsize(file_path)
        exec_time = finish - start
        return { "total_size": size  ,"execution_time" : exec_time}
    return wrapper

