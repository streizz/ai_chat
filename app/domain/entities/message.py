from dataclasses import dataclass
from datetime import datetime
from uuid import UUID, uuid4


@dataclass
class Message:
    id: UUID
    chat_id: UUID
    role: str  # "user" | "assistant"
    content: str
    created_at: datetime

    @staticmethod
    def create(chat_id: UUID, role: str, content: str) -> "Message":
        return Message(
            id=uuid4(),
            chat_id=chat_id,
            role=role,
            content=content,
            created_at=datetime.utcnow(),
        )
