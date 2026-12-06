"""A Pydantic AI toolset exposing Zambo's live tools, plus ask_zambo.

The tool definitions come from the server's own ``tools/list``
response, so the set an agent sees always matches the endpoint. Calls
run through :class:`ZamboClient` in a worker thread, keeping the event
loop free.
"""

from __future__ import annotations

import asyncio
import copy
from typing import Any, Dict, Optional

from pydantic_ai.toolsets import AbstractToolset
from pydantic_ai.tools import ToolDefinition

from .client import ZamboClient

ASK_ZAMBO = "ask_zambo"


def _public_schema(schema: Optional[dict]) -> dict:
    """The tool's JSON schema with the injected key argument removed."""
    schema = copy.deepcopy(schema or {"type": "object", "properties": {}})
    properties = schema.get("properties") or {}
    properties.pop("zambo_key", None)
    schema["properties"] = properties
    if "required" in schema:
        schema["required"] = [
            r for r in schema["required"] if r != "zambo_key"
        ]
    schema.setdefault("type", "object")
    return schema


class ZamboToolset(AbstractToolset):
    """Every live Zambo tool as a Pydantic AI toolset, plus ask_zambo.

    Usage::

        agent = Agent(model, toolsets=[ZamboToolset()])
    """

    def __init__(
        self,
        client: Optional[ZamboClient] = None,
        key: Optional[str] = None,
        toolset_id: Optional[str] = None,
    ) -> None:
        self._client = client or ZamboClient(key=key)
        self._id = toolset_id
        self._specs: Optional[Dict[str, dict]] = None

    @property
    def id(self) -> Optional[str]:
        return self._id

    def _load_specs(self) -> Dict[str, dict]:
        if self._specs is None:
            self._specs = {
                spec["name"]: spec for spec in self._client.list_tools()
            }
        return self._specs

    async def get_tools(self, ctx) -> Dict[str, ToolDefinition]:
        specs = await asyncio.to_thread(self._load_specs)
        tools: Dict[str, ToolDefinition] = {}
        for name, spec in specs.items():
            tools[name] = ToolDefinition(
                name=name,
                description=spec.get("description", ""),
                parameters_json_schema=_public_schema(
                    spec.get("inputSchema")
                ),
            )
        tools[ASK_ZAMBO] = ToolDefinition(
            name=ASK_ZAMBO,
            description=(
                "Ask Zambo to handle one request in plain language. "
                "Zambo routes it across its tools (research, prices, "
                "audits, lead generation, wallet intelligence, and "
                "more) and returns the result with its receipt."
            ),
            parameters_json_schema={
                "type": "object",
                "properties": {
                    "need": {
                        "type": "string",
                        "description": (
                            "Natural-language description of what you need."
                        ),
                    }
                },
                "required": ["need"],
            },
        )
        return tools

    async def call_tool(self, name, tool_args, ctx, tool) -> Any:
        if name == ASK_ZAMBO:
            return await asyncio.to_thread(
                self._client.ask, str(tool_args.get("need", ""))
            )
        return await asyncio.to_thread(
            self._client.call_tool, name, dict(tool_args or {})
        )


def make_ask_zambo(client: Optional[ZamboClient] = None,
                   key: Optional[str] = None):
    """Return a plain ``ask_zambo(need)`` function for @agent.tool use."""
    client = client or ZamboClient(key=key)

    def ask_zambo(need: str) -> str:
        """Ask Zambo to handle one request in plain language.

        Zambo routes it across its tools and returns the result with
        its verifiable receipt.
        """
        return client.ask(need)

    return ask_zambo
