from pathlib import Path 

def get_file_path():
    return Path("app/storage/system.log")


def get_file():
    try: 
        file_path = get_file_path()
        with open(file_path, "a") as file:
                yield file 
    finally : 
         pass 

    