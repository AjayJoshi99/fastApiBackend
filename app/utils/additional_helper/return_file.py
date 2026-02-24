from pathlib import Path 

# returns file path
def get_file_path():
    return Path("app/storage/system.log")


# returns file refference as generator
def get_file():
    try: 
        file_path = get_file_path()
        with open(file_path, "a") as file:
                yield file 
    finally : 
         pass 

    