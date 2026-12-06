"""Zambo tools for Pydantic AI agents.

Every tool call runs on the Zambo execution layer and comes back with a
verifiable receipt, so the work an agent does can be checked by anyone.
"""

from .client import CLAIM_URL, ZAMBO_MCP_URL, ZamboClient
from .toolset import ZamboToolset, make_ask_zambo

__version__ = "0.1.0"

__all__ = [
    "CLAIM_URL",
    "ZAMBO_MCP_URL",
    "ZamboClient",
    "ZamboToolset",
    "make_ask_zambo",
]
