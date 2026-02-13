from pydantic import BaseModel

class GCDRequest(BaseModel) : 
    num1 : str 
    num2 : str


class GCDResponce(BaseModel):
    result : str


class ParenthesesRequest(BaseModel):
    n : int 


class ParenthesesResponse(BaseModel):
    combinations : list[str]


class GroupAnagramRequest(BaseModel):
    words : list[str]


class GroupAnagramResponse(BaseModel):
    groups : list[list[str]]
