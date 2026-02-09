import asyncio
from aiogram import Bot, Dispatcher
from aiogram.types import Message
from langchain_core.messages import HumanMessage
from app.graph import react_graph
from app.config import settings


bot = Bot(token=settings.TOKEN_BOT)
dp = Dispatcher()


@dp.message()
async def message_handlers(message: Message):
    messages = [HumanMessage(content=message.text)]
    result = react_graph.invoke({"messages": messages})
    await message.answer(result["messages"][-1].content)


async def main() -> None:
    print("Бот запущен!")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
