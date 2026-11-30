import time

from loguru import logger

from src import settings
from src.core.http import httpx, HTTPError
from src.core.errors import LLMError


async def completion(messages: list) -> str:
    url = 'https://api.deepseek.com/chat/completions'

    headers = {
        'Authorization': f'Bearer {settings.LLM_KEY}',
        'Content-Type': 'application/json'
    }

    payload = {
        'model': settings.LLM_MODEL,
        'messages': messages,
        'stream': False,
        'thinking': {'type': 'disabled'}
    }

    client = httpx.get_client()
    start = time.perf_counter()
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

    elapsed = time.perf_counter() - start
    logger.info('llm request took {:.2f} seconds', elapsed)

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
            'llm response finish_reason is not stop, finish_reason={}',
            finish_reason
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
    return content


system_prompt = 'You are a helpful assistant.'


async def complete(user_msg):
    messages = [
        {'role': 'system', 'content': system_prompt},
        {'role': 'user', 'content': user_msg}
    ]
    content = await completion(messages)
    ai_message = {'role': 'assistant', 'content': content}
    messages.append(ai_message)
    return content
