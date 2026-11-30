"""Typed Luma client for the Crawlora hosted API."""

from .platform import LumaClient, AsyncLumaClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = LumaClient
AsyncClient = AsyncLumaClient
__version__ = '0.3.0'
DISPLAY_NAME = 'Luma'
PLATFORM = 'luma'
CONTRACT_REVISION = 'sha256:f42a1dccf3bf22094c347f53223922a74ed7eaa182d0eaf7748f7b8442c8a81c'

__all__ = [
    "LumaClient", "AsyncLumaClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
