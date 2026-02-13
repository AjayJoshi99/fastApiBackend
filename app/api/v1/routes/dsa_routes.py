from fastapi import APIRouter, HTTPException
from app.services.dsa_services.gcd_services import GCDServices
from app.services.dsa_services.parentheses_services import ParenthesesGenerator
from app.services.dsa_services.anagram_services import GroupAnagram
from app.api.v1.schemas.dsa_schemas import GCDRequest, GCDResponce, ParenthesesRequest, ParenthesesResponse, GroupAnagramRequest, GroupAnagramResponse

dsa_router = APIRouter() 
    
@dsa_router.post("/dsa/gcd", response_model=GCDResponce)
def compute_gcd(payload: GCDRequest):
    if payload.num1 == "" or payload.num2 == "" : 
        raise HTTPException(status_code=400, detail = "Invalid input it must not be empty!!!")
    return GCDServices().compute(payload)

@dsa_router.post("/dsa/parentheses", response_model= ParenthesesResponse)
def generate_parenthese(payload : ParenthesesRequest):
    if payload.n < 0 : 
        raise HTTPException(status_code=400, detail = "Invalid input it must not be non negetive and integer!!!")
    return ParenthesesGenerator().generate_parentheses(payload)

@dsa_router.post("/dsa/anagrams", response_model= GroupAnagramResponse)
def group_anagram(payload : GroupAnagramRequest) : 
    return GroupAnagram().separate_anagram(payload)