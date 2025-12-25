from abc import ABC, abstractmethod
from typing import Optional

from app.domain.entities.chat import Chat


class ChatRepository(ABC):

    @abstractmethod
    def get_active_chat(self, user_id: str) -> Optional[Chat]:
        pass

    @abstractmethod
    def save(self, chat: Chat) -> None:
        pass
