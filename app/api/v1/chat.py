from fastapi import APIRouter, Header, HTTPException
from pydantic import BaseModel

from app.application.use_cases.send_message import (
    SendMessageCommand,
    SendMessageUseCase,
)
from app.infrastructure.repositories.in_memory_chat_repository import (
    InMemoryChatRepository,
)
from app.infrastructure.repositories.container import chat_repository

router = APIRouter()

# ❗ singleton на всё приложение (ok для in-memory)
use_case = SendMessageUseCase(chat_repository)

class MessageRequest(BaseModel):
    prompt: str
    system_prompt: str


class MessageResponse(BaseModel):
    answer: str


class HistoryMessage(BaseModel):
    role: str
    content: str


class HistoryResponse(BaseModel):
    messages: list[HistoryMessage]


@router.post("/chat/message", response_model=MessageResponse)
async def message(
    body: MessageRequest,
    x_user_id: str = Header(..., alias="X-User-Id"),
):
    if not x_user_id:
        raise HTTPException(
            status_code=400,
            detail="X-User-Id header is required",
        )

    result = await use_case.execute(
        SendMessageCommand(
            user_id=x_user_id,
            system_prompt=body.system_prompt,
            user_message=body.prompt,
        )
    )
    print("REPO ID:", id(chat_repository))


    return MessageResponse(
        answer=result.assistant_message,
    )


@router.get("/chat/history", response_model=HistoryResponse)
async def history(
    x_user_id: str = Header(..., alias="X-User-Id"),
):
    chat = await chat_repository.get_active_chat(x_user_id)
    print("REPO ID:", id(chat_repository))

    if chat is None:
        raise HTTPException(status_code=404, detail="Chat not found")

    return HistoryResponse(
        messages=[
            HistoryMessage(
                role=message.role,
                content=message.content,
            )
            for message in chat.messages
        ]
    )
