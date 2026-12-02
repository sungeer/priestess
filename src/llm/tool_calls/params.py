# 给大模型提示用的 parameters
params_schema = {
    'type': 'object',
    'properties': {
        'location': {
            'type': 'string',
            'description': 'The city and state, e.g. San Francisco, CA'
        }
    },
    'required': ['location']
}


tools = [
    {
        'type': 'function',
        'function': {
            'name': 'get_weather',
            'description': 'Get weather of a location, the user should supply a location first.',
            'parameters': params_schema
        }
    }
]
