# 大模型给出的入参结构
args_schema = {
    'type': 'object',
    'properties': {
        'location': {
            'type': 'string',
            'minLength': 1
        }
    },
    'required': ['location'],
    'additionalProperties': False
}
