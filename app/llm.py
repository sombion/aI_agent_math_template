# /app/llm.py
from langchain_gigachat import GigaChat
from app.tools import tools
from app.config import settings

llm = GigaChat(
    model="GigaChat",
    credentials=settings.GIGACHAT_CREDENTIALS,
    verify_ssl_certs=False,
)

llm_with_tools = llm.bind_tools(tools)
