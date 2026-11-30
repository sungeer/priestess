from src.llm.chat.client import completion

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


async def run():
    user_msg = 'Who are you?'
    content = await complete(user_msg)
    return content
