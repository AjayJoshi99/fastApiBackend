from fastapi import APIRouter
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


additional_router = APIRouter()

@additional_router.post("/logs/create", response_model=CreateFileResponse)
def create_file():
    return createFile().create_file()


@additional_router.post("/logs/append", response_model=AppendMesssageResponse)
def append_message(message: AppendMessageRequest ):
    return appendMessage().append_message(message.message)


@additional_router.get("/logs/read", response_model=ReadLogResponse)
def read_log(limit : int = 50):
    return readLog().read_log(limit)


@additional_router.get("/simulation/sync-wait", response_model=SyncResponse)
def blocking_simulation():
    return blockingSimulation().blocking_simulation()


@additional_router.get("/simulation/async-wait", response_model=AsyncResponse)
async def nonblocking_simulation():
    result = await nonblockingSimulation().nonblocking_simulation()
    return result


@additional_router.post("/logs/append-threaded", response_model=MultithreadingResponse)
async def message_multithreading(payload : MultithreadingRequest):
    return messageThreading().message_threading(payload.message)


@additional_router.get("/compute/primes/{limit}", response_model=MultiprocessResponse)
async def compute_multiprocessing(limit : int = 1000000):
    return computeMultiprocessing().compute_processing(limit)