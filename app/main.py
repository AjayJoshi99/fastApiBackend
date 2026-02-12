from fastapi import FastAPI, Request
from app.api.v1.routes import dsa_routes
from app.middlewares.route_log_middleware import log_requests_middleware

app = FastAPI()

app.middleware("http")(log_requests_middleware)

app.include_router(dsa_routes.dsa_router, prefix="/api/v1")

@app.get('/')
def test_route():
    return { "message" : "App works fine" } 
