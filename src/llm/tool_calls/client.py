from loguru import logger

from src import settings
from src.core.http import httpx, HTTPError
from src.core.errors import LLMError
from src.llm.tool_calls import schema


async def completion(messages: list) -> dict:
    url = 'https://api.deepseek.com/chat/completions'

    headers = {
        'Authorization': f'Bearer {settings.LLM_KEY}',
        'Content-Type': 'application/json'
    }

    payload = {
        'model': settings.LLM_MODEL,
        'messages': messages,
        'stream': False,
        'thinking': {'type': 'disabled'},
        'tools': schema.tools,
        'tool_choice': 'auto'  # 模型可以选择生成消息或调用工具
    }

    client = httpx.get_client()
    try:
        response = await client.post(url, headers=headers, json=payload)
        response.raise_for_status()
        data = response.json()
    except (HTTPError, ValueError):
        logger.exception(
            'llm request failed, url={}, payload={}',
            url, payload
        )
        raise LLMError('llm request failed')

    logger.debug('llm response data={}', data)

    if not isinstance(data, dict):
        logger.error(
            'llm response data is not a dict, type={}, data={}',
            type(data).__name__, data
        )
        raise LLMError('data type is incorrect')

    choices = data.get('choices')
    if not isinstance(choices, list):
        logger.error(
            'llm response choices is not a list, type={}, choices={}',
            type(choices).__name__, choices
        )
        raise LLMError('choices type is incorrect')

    if not choices:
        logger.error('llm response choices is empty')
        raise LLMError('choices is empty')

    choice, *_ = choices
    if not isinstance(choice, dict):
        logger.error(
            'llm response choice is not a dict, type={}, choice={}',
            type(choice).__name__, choice
        )
        raise LLMError('choice type is incorrect')

    finish_reason = choice.get('finish_reason')
    if finish_reason not in ('stop', 'tool_calls'):
        logger.error(
            'llm response finish_reason is invalid, finish_reason={}',
            finish_reason
        )
        raise LLMError('finish_reason is invalid')

    message = choice.get('message')
    if not isinstance(message, dict):
        logger.error(
            'llm response message is not a dict, type={}, message={}',
            type(message).__name__, message
        )
        raise LLMError('message type is incorrect')

    return message
