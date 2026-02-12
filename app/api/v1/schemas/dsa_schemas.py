from pydantic import BaseModel

class GCDRequest(BaseModel) : 
    num1 : str 
    num2 : str

class GCDResponce(BaseModel):
    result : str