from loguru import logger

from src import settings
from src.core.http import httpx, HTTPError
from src.core.errors import LLMError
from src.llm.json_mode import schema
from src.utils import serial, validate


async def structured(messages: list):
    url = 'https://api.deepseek.com/chat/completions'

    headers = {
        'Authorization': f'Bearer {settings.LLM_KEY}',
        'Content-Type': 'application/json'
    }

    payload = {
        'model': settings.LLM_MODEL,
        'messages': messages,
        'max_tokens': 1024,  # 防止 JSON 字符串被中途截断
        'stream': False,
        'thinking': {'type': 'enabled'},
        'reasoning_effort': 'low',
        'response_format': {'type': 'json_object'},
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
    if finish_reason != 'stop':
        logger.error(
            'llm response finish_reason is not stop, finish_reason={}, max_tokens={}',
            finish_reason, payload['max_tokens']
        )
        raise LLMError('finish_reason is not stop')

    message = choice.get('message')
    if not isinstance(message, dict):
        logger.error(
            'llm response message is not a dict, type={}, message={}',
            type(message).__name__, message
        )
        raise LLMError('message type is incorrect')

    content = message.get('content')
    if not isinstance(content, str):
        logger.error(
            'llm response content is not a str, type={}, content={}',
            type(content).__name__, content
        )
        raise LLMError('content type is incorrect')

    if not content:
        logger.error(
            'llm response content is empty, finish_reason={}',
            finish_reason
        )
        raise LLMError('content is empty')

    try:
        parsed = serial.from_json(content)
    except ValueError:
        logger.exception('json decode error, content={}', content)
        raise LLMError('json decode error')

    structured_schema = schema.structured_schema
    validate.json_schema(parsed, structured_schema)
    return parsed
