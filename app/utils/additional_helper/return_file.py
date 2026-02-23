from pathlib import Path 

def get_file_path():
    
    script_dir = Path(__file__).parent
    file_path = script_dir.parent.parent / "storage" / "system.log"

    return file_path


def get_file():
    try: 
        file_path = get_file_path()
        with open(file_path, "a") as file:
                yield file 
    finally : 
         pass 

    