"""Typed Luma client for the Crawlora hosted API."""

from .platform import LumaClient, AsyncLumaClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = LumaClient
AsyncClient = AsyncLumaClient
__version__ = '0.2.0'
DISPLAY_NAME = 'Luma'
PLATFORM = 'luma'
CONTRACT_REVISION = 'sha256:5f30b2f2266da7ab9e14ecce66d09f764823d5a82a53ec880d114a0e1b5f2fcb'

__all__ = [
    "LumaClient", "AsyncLumaClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
