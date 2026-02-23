from fastapi import APIRouter
from app.api.v1.schemas.additional_schemas import CreateFileResponse, AppendMesssageResponse, AppendMessageRequest, ReadLogResponse
from app.services.additional_services.create_file_services import createFile
from app.services.additional_services.append_message import appendMessage

additional_router = APIRouter()

@additional_router.post("/logs/create", response_model=CreateFileResponse)
def create_file():
    return createFile().create_file()


@additional_router.post("/logs/append", response_model=AppendMesssageResponse)
def append_message(message: AppendMessageRequest ):
    return appendMessage().append_message(message.message)


@additional_router.get("/logs/read", response_model=ReadLogResponse)
def read_log(limit : int = 50):
    pass
