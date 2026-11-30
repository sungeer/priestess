from src.llm.json_mode.client import structured
from src.llm.json_mode.prompts import system_prompt


async def complete(user_msg):
    messages = [
        {'role': 'system', 'content': system_prompt},
        {'role': 'user', 'content': user_msg}
    ]
    content = await structured(messages)
    ai_message = {'role': 'assistant', 'content': content}
    messages.append(ai_message)
    return content


async def run():
    user_msg = (
        '你好，我叫张三，电话是13800138000。'
        '我要订2台iPhone 15 Pro Max，单价8999元；'
        '再加1个AirPods Pro，单价1899元。'
        '总共应该是19897元吧？急用，麻烦快点发货！'
    )
    content = await complete(user_msg)
    return content
