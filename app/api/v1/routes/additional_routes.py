from fastapi import APIRouter
from app.api.v1.schemas.additional_schemas import ( CreateFileResponse, AppendMesssageResponse, 
                                                   AppendMessageRequest, ReadLogResponse, 
                                                   MultithreadingRequest, MultithreadingResponse )
from app.services.additional_services.create_file_services import createFile
from app.services.additional_services.append_message import appendMessage
from app.services.additional_services.read_log import readLog
from app.services.additional_services.blocking_simulation import blockingSimulation
from app.services.additional_services.nonblocking_simulation import nonblockingSimulation
from app.services.additional_services.message_threading import messageThreading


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


@additional_router.get("/simulation/sync-wait")
def blocking_simulation():
    blockingSimulation().blocking_simulation()
    return {"message" : "Task completed successfully in 5 seconds"}

@additional_router.get("/simulation/async-wait")
async def nonblocking_simulation():
    nonblockingSimulation().nonblocking_simulation()
    return {"message" : "Task completed successfully in 5 seconds"}


@additional_router.post("/logs/append-threaded", response_model=MultithreadingResponse)
async def message_multithreading(payload : MultithreadingRequest):
    return messageThreading().message_threading(payload.message)