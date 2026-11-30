import asyncio

from src.core.logging import setup_logger
from src.core.http import httpx
from src.llm import chat


async def main():
    setup_logger()
    httpx.init()

    user_msg = 'Who are you?'
    content = await chat.complete(user_msg)
    print(f'content={content}')
    return content


if __name__ == '__main__':
    asyncio.run(main())
