from pydantic import BaseModel

class CreateFileResponse(BaseModel):
        message : str 

class AppendMessageRequest(BaseModel):
        message : str 

class AppendMesssageResponse(BaseModel):
        total_size : int 
        execution_time : int  # in seconds