from typing import Optional

from app.domain.entities.chat import Chat
from app.domain.interfaces.chat_repository import ChatRepository


class InMemoryChatRepository(ChatRepository):
    def __init__(self):
        self._chats: dict[str, Chat] = {}

    async def get_active_chat(self, user_id: str) -> Optional[Chat]:
        return self._chats.get(user_id)

    async def save(self, chat: Chat) -> None:
        self._chats[chat.user_id] = chat
