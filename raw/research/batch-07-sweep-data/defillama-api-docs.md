Your key is saved locally in your browser's storage.

Your API key is sent in the **`x-api-key`** header of requests to **`https://pro-api.llama.fi`**. The `/usage` request puts it at the end of the URL path instead.

When your API key is set, free endpoints switch to their pro-api.llama.fi versions and use the API plan’s higher rate limits.

1.0.0-oas3

OpenAPI 3.0.0

# DefiLlama API

Download OpenAPI Document
json
Download OpenAPI Document
yaml

## Introduction

The free yield endpoints `/pools` and `/chart/{pool}` are deprecated and will shut down soon. The same data remains available on the [API plan](https://defillama.com/subscription) at `/yields/v1/pools` and `/yields/v1/chart/{pool}`.

## Using AI?

DefiLlama offers two ways to use our data with AI:

| Resource | For | Description |
| --- | --- | --- |
| [**llms.txt**](https://api-docs.defillama.com/llms.txt) | AI assistants (ChatGPT, Claude, Cursor, etc.) | Paste this link into your AI assistant for LLM-optimized docs |
| [**MCP Server**](https://defillama.com/mcp) | AI agents | Connect your agent directly to DefiLlama data — 23 tools, requires an API plan |

**Quick start (MCP)** — paste this into your AI agent:

```
Read https://raw.githubusercontent.com/DefiLlama/defillama-skills/refs/heads/master/defillama-setup/SKILL.md and follow the instructions to connect to DefiLlama MCP
```

* * *

## Authentication

The free API needs no key.

**Have an API key?** Send every request to `https://pro-api.llama.fi` with the `x-api-key` header, including the endpoints on this page. Paths get a prefix there (`/protocols` becomes `/api/protocols`, `/prices/current/{coins}` becomes `/coins/prices/current/{coins}`), and each endpoint below lists its keyed URL.

```
curl -H \"x-api-key: YOUR_API_KEY\" https://pro-api.llama.fi/api/protocols
```

The free hosts (`api.llama.fi`, `coins.llama.fi`, `stablecoins.llama.fi`, `yields.llama.fi`) never read a key, so with a key their responses mean:

| Response from a free host | Meaning |
| --- | --- |
| 429 | Free rate limit, even for paying users. Send the request to `pro-api.llama.fi`. |
| 402 | The endpoint needs `pro-api.llama.fi`. It does not mean your subscription expired. |
| 200 | Says nothing about your key, those endpoints need no key. |

One key unlocks every endpoint. There are only two tiers, free (no key) and the API plan, with no add-ons or separate keys. To check a key, open `https://pro-api.llama.fi/usage/{YOUR_API_KEY}`. This endpoint takes the key at the end of the path, not in the header. It returns your remaining credits, like `{\"creditsLeft\": 1000000}`. A key that does not exist gets `{\"creditsLeft\": 0}`, not an error.

Need higher rate limits or priority support? We offer a premium plan for 300$/mo. To get it, go to [https://defillama.com/subscription](https://defillama.com/subscription)

## SDK

**JavaScript** — `npm install defillama/api` — [GitHub](https://github.com/DefiLlama/api-sdk)

**Python** — `pip install defillama-sdk` — [GitHub](https://github.com/DefiLlama/python-sdk)

Quick start (JavaScript):

```ts
import { DefiLlama } from 'defillama/api'

const client = new DefiLlama()
const protocols = await client.tvl.getProtocols()
```

Quick start (Python):

```py
from defillama_sdk import DefiLlama

client = DefiLlama()
protocols = client.tvl.getProtocols()
```

Server

Server:https://api.llama.fi

Client Libraries

nodejspythonShellRubyNode.jsPHP

More

nodejspythonShellRubyNode.jsPHPPythonMore

Shell Curl

## TVL

​Copy link

Retrieve TVL data

TVL Operations

- [get/protocols](https://api-docs.defillama.com/#tag/tvl/GET/protocols)
- [get/protocol/{protocol}](https://api-docs.defillama.com/#tag/tvl/GET/protocol/{protocol})
- [get/v2/historicalChainTvl](https://api-docs.defillama.com/#tag/tvl/GET/v2/historica
[... bytes 4001-51629 omitted, from the middle of line 3 (the full text is 35 lines, 53264 bytes). Full text: [agent-store]/assets/01M8ZSQTAECKZGXSX53NMNXDKG.txt. To see more, Read [agent-store]/assets/01M8ZSQTAECKZGXSX53NMNXDKG.txt#bytes=4001-51629, or a narrower byte range, or Read [agent-store]/assets/01M8ZSQTAECKZGXSX53NMNXDKG.txt#find=<text> to find where a string appears; grep on that file with Shell also works; fetch only the part you need, in the same step as your next tool call if you can. ...]