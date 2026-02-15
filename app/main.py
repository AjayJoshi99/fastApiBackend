from fastapi import FastAPI
from app.db.session import SessionLocal, engine
from app.utils.sql_helper.db_seed import seed_db
from app.db.base import Base
from app.api.v1.routes import dsa_routes
from app.middlewares.route_log_middleware import log_requests_middleware
from app.api.v1.routes import store, analytics

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.middleware("http")(log_requests_middleware)

app.include_router(dsa_routes.dsa_router, prefix="/api/v1")
app.include_router(store.router, prefix="/api/v1")
app.include_router(analytics.router, prefix="/api/v1")


@app.on_event("startup")
def startup_event():
    db = SessionLocal()
    try:
            seed_db(db)
    finally:
        db.close()

@app.get('/')
def test_route():
    return { "message" : "App works fine" } 
