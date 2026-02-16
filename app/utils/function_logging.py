import logging
import functools
from pathlib import Path

# Ensure the log directory exists
log_file = Path("app/logs/all_logs.txt")
log_file.parent.mkdir(parents=True, exist_ok=True)

# Configure the shared logger
logger = logging.getLogger("app_logger")
logger.setLevel(logging.INFO)

# Create a file handler
file_handler = logging.FileHandler(log_file)
formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
file_handler.setFormatter(formatter)
logger.addHandler(file_handler)

# Define the Function Logger Decorator
def log_function(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        logger.info(f"Function Start: {func.__name__} | Args: {args[1] if len(args)>1 else ' '} | Kwargs: {kwargs}   ")
        try:
            result = func(*args, **kwargs)
            logger.info(f"Function Success: {func.__name__} | Result: {result}")
            return result
        except Exception as e:
            logger.error(f"Function Error: {func.__name__} | Exception: {str(e)}")
            raise e
    return wrapper