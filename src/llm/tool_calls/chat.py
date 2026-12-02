from loguru import logger

from src.core.errors import LLMError
from src.llm.json_mode.schema import validate_struct
from src.llm.tool_calls import schema, funcs
from src.llm.tool_calls.client import completion
from src.llm.tool_calls.prompts import system_prompt
from src.utils import serial


func_map = {
    'get_weather': funcs.get_weather
}


# 执行工具
def call_tool(tool_call: dict):
    if not isinstance(tool_call, dict):
        logger.error(
            'tool_call is not a dict, type={}, tool_call={}',
            type(tool_call).__name__, tool_call
        )
        raise LLMError('tool_call type is incorrect')

    tool_call_id = tool_call.get('id')
    if not isinstance(tool_call_id, str) or not tool_call_id:
        logger.error(
            'tool_call id is invalid, type={}, tool_call={}',
            type(tool_call_id).__name__, tool_call
        )
        raise LLMError('tool_call id is invalid')

    function = tool_call.get('function')
    if not isinstance(function, dict):
        logger.error(
            'tool_call function is not a dict, type={}, tool_call={}',
            type(function).__name__, tool_call
        )
        raise LLMError('tool_call function type is incorrect')

    name = function.get('name')
    fn = func_map.get(name)  # 函数名
    if fn is None:
        logger.error('tool_call function is unknown, name={}, tool_call={}', name, tool_call)
        raise LLMError('tool_call function is unknown')

    arguments = function.get('arguments')  # 入参
    if not isinstance(arguments, str):
        logger.error(
            'tool_call arguments is not a str, type={}, tool_call={}',
            type(arguments).__name__, tool_call
        )
        raise LLMError('tool_call arguments type is incorrect')

    try:
        args = serial.from_json(arguments)
    except ValueError:
        logger.exception('tool_call arguments json decode error, arguments={}', arguments)
        raise LLMError('tool_call arguments json decode error')

    validate_struct(args, schema.tool_schema)

    result = fn(**args)
    return {
        'role': 'tool',
        'tool_call_id': tool_call_id,
        'content': str(result)
    }


async def complete(user_msg, max_rounds=5):
    messages = [
        {'role': 'system', 'content': system_prompt},
        {'role': 'user', 'content': user_msg}
    ]
    for _ in range(max_rounds):
        message = await completion(messages)
        messages.append(message)

        tool_calls = message.get('tool_calls')
        if not tool_calls:
            content = message.get('content')
            if not isinstance(content, str) or not content:
                logger.error(
                    'llm response content is empty, message={}', message
                )
                raise LLMError('content is empty')
            return content

        if not isinstance(tool_calls, list):
            logger.error(
                'llm response tool_calls is not a list, type={}, tool_calls={}',
                type(tool_calls).__name__, tool_calls
            )
            raise LLMError('tool_calls type is incorrect')

        for tool_call in tool_calls:
            messages.append(call_tool(tool_call))  # 执行工具

    logger.error('tool call rounds exceeded, max_rounds={}', max_rounds)
    raise LLMError('tool call rounds exceeded')


async def run():
    user_msg = "How's the weather in Hangzhou, Zhejiang?"
    content = await complete(user_msg)
    return content
