"""Quickstart: run one Zambo job from Pydantic AI and print its receipt.

Set ZAMBO_KEY to your trial or pass key first (claim a free 72-hour
trial at https://zambo.dev/pricing/#free-trial). Without a key the call
still returns, carrying the claim path instead of a result.
"""

import asyncio

from pydanticai_zambo import ZamboToolset


async def main() -> None:
    toolset = ZamboToolset()
    tools = await toolset.get_tools(None)
    print(f"{len(tools)} Zambo tools loaded")
    result = await toolset.call_tool(
        "live_price", {"symbol": "BTC"}, None, tools["live_price"]
    )
    print(result)


if __name__ == "__main__":
    asyncio.run(main())
