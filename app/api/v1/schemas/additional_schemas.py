from pydantic import BaseModel
from typing import List

class CreateFileResponse(BaseModel):
        message : str 


class AppendMessageRequest(BaseModel):
        message : str 


class AppendMesssageResponse(BaseModel):
        total_size : int 
        execution_time : float  # in seconds


class ReadLogResponse(BaseModel):
        total_line_returned : int 
        log_list : List[str]