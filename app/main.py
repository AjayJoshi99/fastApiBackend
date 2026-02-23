from fastapi import FastAPI
from app.api.v1.routes import analytical_routes, core_routes, dsa_routes, additional_routes
from app.middlewares.route_log_middleware import log_requests_middleware
from app.db.database_connection import Base, SessionLocal, engine
from app.utils.sql_helpers.db_seed import seed_db

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.middleware("http")(log_requests_middleware)

# app.include_router(dsa_routes.dsa_router, prefix="/api/v1")
# app.include_router(core_routes.router, prefix="/api/v1")
# app.include_router(analytical_routes.router, prefix="/api/v1")
app.include_router(additional_routes.additional_router, prefix="/api/v1")


# @app.get('/')
# def test_route():
#     db = SessionLocal()
#     try:
#             seed_db(db)
#     finally:
#         db.close()
#     return { "message" : "App works fine" } 


    
