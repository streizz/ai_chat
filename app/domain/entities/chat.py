from dataclasses import dataclass, field
from datetime import datetime
from uuid import UUID, uuid4

from .message import Message


@dataclass
class Chat:
    id: UUID
    user_id: str
    system_prompt: str
    messages: list[Message] = field(default_factory=list)
    created_at: datetime = field(default_factory=datetime.utcnow)

    @staticmethod
    def create(user_id: str, system_prompt: str) -> "Chat":
        return Chat(
            id=uuid4(),
            user_id=user_id,
            system_prompt=system_prompt,
        )

    def add_message(self, message: Message) -> None:
        self.messages.append(message)
