import asyncio

from src.core.logging import setup_logger
from src.core.http import httpx
from src.llm.chat import chat as common
from src.llm.json_mode import chat as structured


async def main(function_name):
    setup_logger()
    httpx.init()

    func_map = {
        'complete': common,
        'structured': structured
    }
    fn = func_map[function_name]
    content = await fn.run()
    print(f'content={content}')
    return content


if __name__ == '__main__':
    func_name = 'structured'
    asyncio.run(main(func_name))
