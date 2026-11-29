"""Typed Luma client for the Crawlora hosted API."""

from .platform import LumaClient, AsyncLumaClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = LumaClient
AsyncClient = AsyncLumaClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Luma'
PLATFORM = 'luma'
CONTRACT_REVISION = 'sha256:1bd4a5a5016d82f4e03982650091822d9fd32cb21ffb925df507fba88b609922'

__all__ = [
    "LumaClient", "AsyncLumaClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
