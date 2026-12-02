from loguru import logger
from jsonschema import validate, ValidationError

from src.core.errors import LLMError


def json_schema(data, schema):
    try:
        validate(data, schema)
    except ValidationError as e:
        logger.error(
            'json schema validation failed, path={}, message={}, raw={}',
            list(e.absolute_path), e.message, data
        )
        raise LLMError('json schema validation failed')
