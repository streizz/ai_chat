from app.domain.entities.message import Message
from app.domain.interfaces.chat_repository import ChatRepository
from app.domain.entities.chat import Chat
from dataclasses import dataclass


@dataclass
class SendMessageCommand:
    user_id: str
    system_prompt: str
    user_message: str

@dataclass
class SendMessageResult:
    assistant_message: str
    chat: Chat


class SendMessageUseCase:
    def __init__(self, chat_repository: ChatRepository) -> None:
        self._chat_repository = chat_repository

    async def execute(self, command: SendMessageCommand) -> SendMessageResult:
        # 1. Получаем или создаём чат
        chat = await self._chat_repository.get_active_chat(command.user_id)

        if chat is None:
            chat = Chat.create(
                user_id=command.user_id,
                system_prompt=command.system_prompt,
            )
            chat.add_message(
                role="system",
                content=command.system_prompt,
            )

        # 2. Добавляем сообщение пользователя
        chat.add_message(
            role="user",
            content=command.user_message,
        )

        # 3. Заглушка ассистента (вместо LLM)
        assistant_reply = "🤖 Заглушка ответа ИИ"

        chat.add_message(
            role="assistant",
            content=assistant_reply,
        )

        # 4. Сохраняем состояние
        await self._chat_repository.save(chat)

        # 5. Возвращаем результат
        return SendMessageResult(
            assistant_message=assistant_reply,
            chat=chat,
        )
