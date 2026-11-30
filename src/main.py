import asyncio

from src.core.logging import setup_logger
from src.core.http import httpx
from src.llm.chat import chat as common
from src.llm.json_mode import chat as structured
from src.llm.tool_calls import chat as tools


async def main(function_name):
    setup_logger()
    httpx.init()

    func_map = {
        'complete': common,
        'structured': structured,
        'tool_calls': tools
    }
    fn = func_map[function_name]
    content = await fn.run()
    print(f'content={content}')
    return content


if __name__ == '__main__':
    func_name = 'tool_calls'
    asyncio.run(main(func_name))
