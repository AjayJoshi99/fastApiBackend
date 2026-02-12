from fastapi import APIRouter
from app.services.dsa_services.gcd_services import GCDServices
from app.api.v1.schemas.dsa_schemas import GCDRequest, GCDResponce

dsa_router = APIRouter() 
    
@dsa_router.post("/dsa/gcd", response_model=GCDResponce)
def compute_gcd(payload: GCDRequest):
    return GCDServices().compute(payload)
