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


class SyncResponse(BaseModel):
        message : str 


class AsyncResponse(BaseModel):
        message : str 


class MultithreadingRequest(BaseModel):
        message : List[str]

  
class MultithreadingResponse(BaseModel):
        no_of_messasge : int 
        unique_thread_count : int 
        execution_time : float


class MultiprocessResponse(BaseModel):
        total_prime : int 
        process_used : int 
        execution_time : float 