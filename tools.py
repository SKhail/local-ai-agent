from pathlib import Path
import pandas as pd

# path for files
DOC_PATH = Path(__file__).resolve().parent / 'documents'


def multiplication(a: int, b: int) -> int:
    """
    Multiple two numbers
    
    Args:
        a: the first int value 
        b: the second int value

    return:
        int: the multiplication of the two values
    
    """
    print("Multiplication tool executed")
    return a * b

def addition(a: int, b: int) -> int:
    """
    Add two numbers 

    Args:
            a: the first int value 
            b: the second int value
    
        return:
        int: the two values added together 

    """
    print("addition tool is excuted")

    return a + b

def subtraction(a: int, b: int) -> int:
    """
    Minus two numbers 

    Args:
            a: the first int value 
            b: the second int value
    
        return:
        int: return the minue value

    """
    print("subtraction tool is excuted")

    return a - b



# Fallback function if no tool is available 
def unknowntool():
    return(" Unknown Tool!")


# finding documentation folder to read the files within it
def list_available_files():
    try:
        # To check the whole folder and find .csv and .txt     
        if not DOC_PATH.is_dir():
            print("Error: Document Folder is not found")
            return None   # Gaude clase 

        files = []
        for file in DOC_PATH.glob("*"):
                if file.suffix in {".csv", ".txt"} and file.is_file():
                    files.append(file.name)
        return files
    except OSError as e:
        print(f"Filesystem error: {e}")
        return None

# finding documentation folder to read the files within it
def load_files(filenames: str):
    try:
        safe_name = Path(filenames).name
        file_path = (DOC_PATH / safe_name).resolve()

        if not file_path.is_relative_to(DOC_PATH.resolve()):
            return f"Error: Unauthorised file access"
        if file_path.suffix.lower() not in {".csv", ".txt"}:
            return f"Error only .csv and .txt files are supported"
         
        read_file =  pd.read_csv(file_path)
        if read_file.empty:
            return  f"Error The file is empty"
        
        return read_file.describe(include="all").to_string()
    except OSError as e:  
        print(f"Error Reading files: {e}")
        return None






