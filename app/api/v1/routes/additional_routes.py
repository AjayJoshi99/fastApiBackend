from fastapi import APIRouter, Depends
import time
from datetime import datetime
from app.db.database_connection import get_db
from sqlalchemy.orm import Session
from app.api.v1.schemas.additional_schemas import ( CreateFileResponse, AppendMesssageResponse, 
                                                   AppendMessageRequest, ReadLogResponse, 
                                                   MultithreadingRequest, MultithreadingResponse,
                                                    MultiprocessResponse,
                                                    SyncResponse, 
                                                     AsyncResponse )
from app.services.additional_services.create_file_services import createFile
from app.services.additional_services.append_message import appendMessage
from app.services.additional_services.read_log import readLog
from app.services.additional_services.blocking_simulation import blockingSimulation
from app.services.additional_services.nonblocking_simulation import nonblockingSimulation
from app.services.additional_services.message_threading import messageThreading
from app.services.additional_services.compute_multiprocessing import computeMultiprocessing
from app.services.additional_services.log_create import logService

additional_router = APIRouter()

@additional_router.get("/logs/create", response_model=CreateFileResponse)
def create_file(db: Session = Depends(get_db)):
    start = time.perf_counter()
    result = createFile().create_file()
    finish = time.perf_counter()
    logService(db).log_service(finish-start, "Sync", str(datetime.now())[:22])
    return result


@additional_router.post("/logs/append", response_model=AppendMesssageResponse)
def append_message(message: AppendMessageRequest, db: Session = Depends(get_db) ):
    start = time.perf_counter()
    result = appendMessage().append_message(message.message)
    finish = time.perf_counter()
    logService(db).log_service(finish-start, "Sync",str(datetime.now())[:22])
    return result


@additional_router.get("/logs/read", response_model=ReadLogResponse)
def read_log(limit : int = 50, db: Session = Depends(get_db)): 
    start = time.perf_counter()
    result = readLog().read_log(limit)
    finish = time.perf_counter()
    logService(db).log_service(finish-start, "Sync",str(datetime.now())[:22])
    return result


@additional_router.get("/simulation/sync-wait", response_model=SyncResponse)
def blocking_simulation(db: Session = Depends(get_db)):
    start = time.perf_counter()
    result = blockingSimulation().blocking_simulation()
    finish = time.perf_counter()
    logService(db).log_service(finish-start, "Sync",str(datetime.now())[:22])
    return result


@additional_router.get("/simulation/async-wait", response_model=AsyncResponse)
async def nonblocking_simulation(db: Session = Depends(get_db)):
    start = time.perf_counter()
    result = await nonblockingSimulation().nonblocking_simulation()
    finish = time.perf_counter()
    logService(db).log_service(finish-start, "Async",str(datetime.now())[:22])
    return result


@additional_router.post("/logs/append-threaded", response_model=MultithreadingResponse)
async def message_multithreading(payload : MultithreadingRequest, db: Session = Depends(get_db)):
    start = time.perf_counter()
    result = messageThreading().message_threading(payload.message)
    finish = time.perf_counter()
    logService(db).log_service(finish-start, "Multithreading",str(datetime.now())[:22])
    return result


@additional_router.get("/compute/primes/{limit}", response_model=MultiprocessResponse)
async def compute_multiprocessing(limit : int = 1000000, db: Session = Depends(get_db)):
    start = time.perf_counter()
    result = computeMultiprocessing().compute_processing(limit)
    finish = time.perf_counter()
    logService(db).log_service(finish-start, "Multiprocessing",str(datetime.now())[:22])
    return result