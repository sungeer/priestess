r = {
    'id': '62f717da-d7b6-4296-9999-30d172fc3ae0',
    'object': 'chat.completion',
    'created': 1796205425,
    'model': 'deepseek-flash',
    'choices': [
        {
            'index': 0,
            'message': {
                'role': 'assistant',
                'content': '',
                'tool_calls': [
                    {
                        'index': 0,
                        'id': 'call_00_yLj4KwwY6eDDwJ05upFo6825',
                        'type': 'function',
                        'function': {
                            'name': 'get_weather',
                            'arguments': '{"location": "Hangzhou, Zhejiang"}'
                        }
                    }
                ]
            },
            'logprobs': None,
            'finish_reason': 'tool_calls'
        }
    ],
    'usage': {
        'prompt_tokens': 329,
        'completion_tokens': 43,
        'total_tokens': 372,
        'prompt_tokens_details': {
            'cached_tokens': 128
        },
        'prompt_cache_hit_tokens': 128,
        'prompt_cache_miss_tokens': 201
    },
    'system_fingerprint': 'bc19ba97cbe016479903222bb1578db6'
}
