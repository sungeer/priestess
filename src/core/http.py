from contextlib import suppress

import httpx2

HTTPError = httpx2.HTTPError

Timeout = httpx2.Timeout


class _AsyncClientHolder:

    def __init__(self):
        self._client = None

    def init(self):
        self._client = httpx2.AsyncClient(
            timeout=httpx2.Timeout(
                connect=5.0,
                read=30.0,
                write=5.0,
                pool=5.0
            ),
            limits=httpx2.Limits(
                max_connections=100,
                keepalive_expiry=None,
            ),
            verify=False,
        )

    def get_client(self):
        if self._client is None:
            raise RuntimeError('HTTP client not initialized')
        return self._client

    async def aclose(self):
        if self._client is not None:
            with suppress(Exception):
                await self._client.aclose()
            self._client = None


httpx = _AsyncClientHolder()
