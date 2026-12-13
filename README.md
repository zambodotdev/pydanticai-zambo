# pydanticai-zambo

Zambo tools for Pydantic AI agents. Your agent runs a real job on the
Zambo execution layer and gets back a **verifiable receipt** for it: a
public record anyone can open and check, showing the tool that ran, its
inputs, and its saved output.

## Start free: the 72-hour trial

Send this call to https://zambo.dev/mcp exactly as written, with your email in place of the placeholder:

```json
{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"request_trial","arguments":{"email":"you@example.com"}}}
```

Then open the confirmation link that email sends you.
Your 72 hours start on your first real work call and cover all 154 tools; no card, no account.

## Quickstart: a job, then its receipt

```bash
pip install pydanticai-zambo
```

```python
import asyncio
from pydanticai_zambo import ZamboToolset

async def main():
    toolset = ZamboToolset()  # reads ZAMBO_KEY from the environment
    tools = await toolset.get_tools(None)
    print(f"{len(tools)} Zambo tools loaded")
    result = await toolset.call_tool(
        "live_price", {"symbol": "BTC"}, None, tools["live_price"]
    )
    print(result)
    # BTC - $46,698.46 USD ... Receipt: https://zambo.dev/run/<id>
    # Open the receipt URL: the call, its inputs, and its output,
    # checkable by anyone at https://zambo.dev/verify/

asyncio.run(main())
```

That receipt is the point. When your agent does work for someone, you
do not ask them to trust a summary. You hand them the receipt.

## Hand the toolset to an agent

```python
from pydantic_ai import Agent
from pydanticai_zambo import ZamboToolset

agent = Agent("openai:gpt-5", toolsets=[ZamboToolset()])
```

One tool is generated per live Zambo tool, straight from the server's
own schemas, so the tool set your agent sees always matches the
endpoint at https://zambo.dev/mcp (154 tools on the full surface).

## Just ask, in plain language

The toolset also carries `ask_zambo`: describe the job in one sentence
and Zambo routes it across its tools (research, prices, audits, lead
generation, wallet intelligence, and more) and returns the result with
its receipt. Prefer a plain function? `make_ask_zambo()` returns an
`ask_zambo(need)` callable for `@agent.tool` registration.

## Keys

Calls need a Zambo trial or pass key. Pass it in with
`ZamboToolset(key=...)` or set `ZAMBO_KEY` in the environment. The key
rides inside each call and is never printed.

No key yet? Calls still return, with the claim path instead of a dead
error, so an agent can start the trial above and retry the same call.

Want to check the receipt idea before committing to anything? PROVE
IT level 2 is keyless: six receipts, three genuine and three
tampered, and you check each one against the public verify endpoint.
No key, no inbox, no signup:
https://rambozambodotdev.gitlab.io/aer1-hub/prove-it.html

After the trial, a Day Pass is $0.99 for 24 hours, the Zambo Pass is
$29 for 30 days, or Lifetime is $250 once. One payment, no
auto-renewal. AER-1 has 50+ independent implementers; teams running
client work on the record usually start with the Pilot: $149 entry,
credited toward the $999 full pilot (https://zambo.dev/pricing).

## What Zambo is

Zambo is the verifiable work layer for AI: 154 tools (research, prices,
audits, memory, cross-AI handover, and more), a clean handover when
work moves between AIs, and a verifiable receipt for every job, built
on AER-1, the open agent execution receipt standard.

Created by Brennan Zambo. https://zambo.dev
