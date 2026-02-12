import time
import uuid
from fastapi import Request
from app.utils.function_logging import logger


async def log_requests_middleware(request: Request, call_next):
    request_id = str(uuid.uuid4())
    endpoint = request.url.path
    start_time = time.perf_counter()

    response = await call_next(request)
    
    execution_time = time.perf_counter() - start_time
    
    logger.info(
        f"ID: {request_id} | Endpoint: {endpoint} | "
        f"Method: {request.method} | Status: {response.status_code} | "
        f"Time: {execution_time:.4f}s"
    )
    
    response.headers["X-Request-ID"] = request_id
    return response