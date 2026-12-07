> ## Documentation Index
>
> Fetch the complete documentation index at: [/llms.txt](https://docs.kraken.com/llms.txt)
>
> Use this file to discover all available pages before exploring further.

[Skip to main content](https://docs.kraken.com/api-reference/market-data/get-ohlc-data#content-area)

Assistant

Responses are generated using AI and may contain mistakes.

Get OHLC Data

cURL

```
curl --request GET \\
  --url 'https://api.kraken.com/0/public/OHLC?interval=1'
```

```
import requests

url = \"https://api.kraken.com/0/public/OHLC?interval=1\"

response = requests.get(url)

print(response.text)
```

```
const options = {method: 'GET'};

fetch('https://api.kraken.com/0/public/OHLC?interval=1', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```
package main

import (
\t\"fmt\"
\t\"net/http\"
\t\"io\"
)

func main() {

\turl := \"https://api.kraken.com/0/public/OHLC?interval=1\"

\treq, _ := http.NewRequest(\"GET\", url, nil)

\tres, _ := http.DefaultClient.Do(req)

\tdefer res.Body.Close()
\tbody, _ := io.ReadAll(res.Body)

\tfmt.Println(string(body))

}
```

200

```
{
  \"error\": [],
  \"result\": {
    \"XXBTZUSD\": [\\
      [\\
        1688671200,\\
        \"30306.1\",\\
        \"30306.2\",\\
        \"30305.7\",\\
        \"30305.7\",\\
        \"30306.1\",\\
        \"3.39243896\",\\
        23\\
      ],\\
      [\\
        1688671260,\\
        \"30304.5\",\\
        \"30304.5\",\\
        \"30300.0\",\\
        \"30300.0\",\\
        \"30300.0\",\\
        \"4.42996871\",\\
        18\\
      ],\\
      [\\
        1688671320,\\
        \"30300.3\",\\
        \"30300.4\",\\
        \"30291.4\",\\
        \"30291.4\",\\
        \"30294.7\",\\
        \"2.13024789\",\\
        25\\
      ],\\
      [\\
        1688671380,\\
        \"30291.8\",\\
        \"30295.1\",\\
        \"30291.8\",\\
        \"30295.0\",\\
        \"30293.8\",\\
        \"1.01836275\",\\
        9\\
      ]\\
    ],
    \"last\": 1688672160
  }
}
```

GET

/

public

/

OHLC

Try it

Get OHLC Data

cURL

```
curl --request GET \\
  --url 'https://api.kraken.com/0/public/OHLC?interval=1'
```

```
import requests

url = \"https://api.kraken.com/0/public/OHLC?interval=1\"

response = requests.get(url)

print(response.text)
```

```
const options = {method: 'GET'};

fetch('https://api.kraken.com/0/public/OHLC?interval=1', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```
package main

import (
\t\"fmt\"
\t\"net/http\"
\t\"io\"
)

func main() {

\turl := \"https://api.kraken.com/0/public/OHLC?interval=1\"

\treq, _ := http.NewRequest(\"GET\", url, nil)

\tres, _ := http.DefaultClient.Do(req)

\tdefer res.Body.Close()
\tbody, _ := io.ReadAll(res.Body)

\tfmt.Println(string(body))

}
```

200

```
{
  \"error\": [],
  \"result\": {
    \"XXBTZUSD\": [\\
      [\\
        1688671200,\\
        \"30306.1\",\\
        \"30306.2\",\\
        \"30305.7\",\\
        \"30305.7\",\\
        \"30306.1\",\\
        \"3.39243896\",\\
        23\\
      ],\\
      [\\
        1688671260,\\
        \"30304.5\",\\
        \"30304.5\",\\
        \"30300.0\",\\
        \"30300.0\",\\
        \"30300.0\",\\
        \"4.42996871\",\\
        18\\
      ],\\
      [\\
        1688671320,\\
        \"30300.3\",\\
        \"30300.4\",\\
        \"30291.4\",\\
        \"30291.4\",\\
        \"30294.7\",\\
        \"2.13024789\",\\
        25\\
      ],\\
      [\\
        1688671380,\\
        \"30291.8\",\\
        \"30295.1\",\\
        \"30291.8\",\\
        \"30295.0\",\\
        \"30293.8\",\\
        \"1.01836275\",\\
        9\\
  
[... lines 3-27 omitted (25 lines, 98271 bytes; the full text is 56 lines, 104175 bytes). Full text: [agent-store]/assets/01M8ZST6MB4525YT2594D99MJ9.txt. To see more, Read that file with offset 3 and limit 25, or Read [agent-store]/assets/01M8ZST6MB4525YT2594D99MJ9.txt#find=<text> to find where a string appears; grep -n on it with Shell also works; fetch only the part you need, in the same step as your next tool call if you can. ...]
    "ogImage": "https://kraken.mintlify.site/_mintlify/api/og/v2?division=Market+Data&title=Get+OHLC+Data&description=Retrieve+OHLC+market+data.%0AThe+last+entry+in+the+OHLC+array+is+for+the+current%2C+not-yet-committed+timeframe%2C+and+will+always+be+present%2C+regardless+of+the+value&theme=7c83518b6ee35b34e1d9f5ea&signature=41004483b205e88e1db9bf16effd2c2c39932d127bb7d437a07d52da433e474b",
    "og:image:height": "630",
    "application-name": "Kraken Developers",
    "twitter:image:width": "1200",
    "ogDescription": "Retrieve OHLC market data. The last entry in the OHLC array is for the current, not-yet-committed timeframe, and will always be present, regardless of the value of since. Returns up to 720 of the most recent entries (older data cannot be retrieved, regardless of the value of since).",
    "favicon": "https://docs.kraken.com/mintlify-assets/_mintlify/favicons/kraken/WtiP_7MUCtGxw5vL/_generated/favicon/android-chrome-192x192.png",
    "scrapeId": "[agent-id]",
    "sourceURL": "https://docs.kraken.com/api/docs/rest-api/get-ohlc-data/",
    "url": "https://docs.kraken.com/api-reference/market-data/get-ohlc-data",
    "statusCode": 200,
    "contentType": "text/html; charset=utf-8",
    "proxyUsed": "basic",
    "cacheState": "hit",
    "cachedAt": "2026-12-04T04:33:27.315Z",
    "creditsUsed": 1,
    "concurrencyLimited": false
  },
  "feedbackTool": {
    "name": "firecrawl_feedback",
    "when": "Optional, right after reading this page: say whether it had what you needed, and what was missing, wrong or not loaded. Firecrawl uses it to fix pages that scrape badly.",
    "arguments": {
      "endpoint": "scrape",
      "jobId": "[agent-id]",
      "rating": "<good | partial | bad>",
      "note": "<what was right, wrong or missing>",
      "conversationId": "[agent-id]"
    }
  }
}
Structured content (JSON) the tool also returned:
{"markdown":"> ## Documentation Index
>
> Fetch the complete documentation index at: [/llms.txt](https://docs.kraken.com/llms.txt)
>
> Use this file to discover all available pages before exploring further.

[Skip to main content](https://docs.kraken.com/api-reference/market-data/get-ohlc-data#content-area)

Assistant

Responses are generated using AI and may contain mistakes.

Get OHLC Data

cURL

```
curl --request GET \\
  --url 'https://api.kraken.com/0/public/OHLC?interval=1'
```

```
import requests

url = \"https://api.kraken.com/0/public/OHLC?interval=1\"

response = requests.get(url)

print(response.text)
```

```
const options = {method: 'GET'};

fetch('https://api.kraken.com/0/public/OHLC?interval=1', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```
package main

import (
\t\"fmt\"
\t\"net/http\"
\t\"io\"
)

func main() {

\turl := \"https://api.kraken.com/0/public/OHLC?interval=1\"

\treq, _ := http.NewRequest(\"GET\", url, nil)

\tres, _ := http.DefaultClient.Do(req)

\tdefer res.Body.Close()
\tbody, _ := io.ReadAll(res.Body)

\tfmt.Println(string(body))

}
```

200

```
{
  \"error\": [],
  \"result\": {
    \"XXBTZUSD\": [\\
      [\\
        1688671200,\\
        \"30306.1\",\\
        \"30306.2\",\\
        \"30305.7\",\\
        \"30305.7\",\\
        \"30306.1\",\\
        \"3.39243896\",\\
        23\\
      ],\\
      [\\
        1688671260,\\
        \"30304.5\",\\
        \"30304.5\",\\
        \"30300.0\",\\
        \"30300.0\",\\
        \"30300.0\",\\
        \"4.42996871\",\\
        18\\
      ],\\
      [\\
        1688671320,\\
        \"30300.3\",\\
        \"30300.4\",\\
        \"30291.4\",\\
        \"30291.4\",\\
        \"30294.7\",\\
        \"2.13024789\",\\
        25\\
      ],\\
      [\\
        1688671380,\\
        \"30291.8\",\\
        \"30295.1\",\\
        \"30291.8\",\\
        \"30295.0\",\\
        \"30293.8\",\\
        \"1.01836275\",\\
        9\\
      ]\\
    ],
    \"last\": 1688672160
  }
}
```

GET

/

public

/

OHLC

Try it

Get OHLC Data

cURL

```
curl --request GET \\
  --url 'https://api.kraken.com/0/public/OHLC?interval=1'
```

```
import requests

url = \"https://api.kraken.com/0/public/OHLC?interval=1\"

response = requests.get(url)

print(response.text)
```

```
const options = {method: 'GET'};

fetch('https://api.kraken.com/0/public/OHLC?interval=1', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```
package main

import (
\t\"fmt\"
\t\"net/http\"
\t\"io\"
)

func main() {

\turl := \"https://api.kraken.com/0/public/OHLC?interval=1\"

\treq, _ := http.NewRequest(\"GET\", url, nil)

\tres, _ := http.DefaultClient.Do(req)

\tdefer res.Body.Close()
\tbody, _ := io.ReadAll(res.Body)

\tfmt.Println(string(body))

}
```

200

```
{
  \"error\": [],
  \"result\": {
    \"XXBTZUSD\": [\\
      [\\
        1688671200,\\
        \"30306.1\",\\
        \"30306.2\",\\
        \"30305.7\",\\
        \"30305.7\",\\
        \"30306.1\",\\
        \"3.39243896\",\\
        23\\
      ],\\
      [\\
        1688671260,\\
        \"30304.5\",\\
        \"30304.5\",\\
        \"30300.0\",\\
        \"30300.0\",\\
        \"30300.0\",\\
        \"4.42996871\",\\
        18\\
      ],\\
      [\\
        1688671320,\\
        \"30300.3\",\\
        \"30300.4\",\\
        \"30291.4\",\\
        \"30291.4\",\\
        \"30294.7\",\\
        \"2.13024789\",\\
        25\\
      ],\\
      [\\
        1688671380,\\
        \"30291.8\",\\
        \"30295.1\",\\
        \"30291.8\",\\
        \"30295.0\",\\
        \"30293.8\",\\
        \"1.01836275\",\\
        9\\
      ]\\
    ],
    \"last\": 1688672160
  }
}
```

#### Query Parameters

[Navigate to header: pair](https://docs.kraken.com/api-reference/market-data/get-ohlc-data#parameter-pair)

pair

string

required

Asset pair to get data for

[Navigate to header: assetVersion](https://docs.kraken.com/api-reference/market-data/get-ohlc-data#parameter-asset-version)

assetVersion

enum<integer>

Controls whether response keys and asset identifier fields use Kraken's internal names or display names.

- Omitted (default): internal names are used. Asset keys use legacy `X`/`Z`-prefixed format (`XXBT`, `ZUSD`). Pair keys use the internal format (`XXBTZUSD`). Asset identifier fields (`base`, `quote`, `fee_volume_currency`) also use internal names.
- `assetVersion=1`: display names are used. Asset keys become their canonical display names (`BTC`, `USD`). Pair keys become the slash-separated display format (`BTC/USD`). On `/public/AssetPairs`, the `base`, `quote`, and `fee_volume_currency` fields also switch to display names.

Only `assetVersion=1` is currently supported. The `altname` and `wsname` fields are not affected by this parameter.

Available options:

`1`

[Navigate to header: interval](https://docs.kraken.com/api-reference/market-data/get-ohlc-data#parameter-interval)

interval

enum<integer>

default:1

Time frame interval in minutes

Available options:

`1`,

`5`,

`15`,

`30`,

`60`,

`240`,

`1440`,

`10080`,

`21600`

[Navigate to header: since](https://docs.kraken.com/api-reference/market-data/get-ohlc-data#parameter-since)

since

integer

Return OHLC entries since the given timestamp (intended for incremental updates)

[Navigate to header: asset_class](https://docs.kraken.com/api-reference/market-data/get-ohlc-data#parameter-asset-class)

asset\\_class

enum<string>

This parameter is required on requests for non-crypto pairs, i.e. use `tokenized_asset` for xStocks.

Available options:

`tokenized_asset`

#### Response

200 - application/json

OHLC data retrieved.

[Navigate to header: result](https://docs.kraken.com/api-reference/market-data/get-ohlc-data#response-result)

result

object

Showchild attributes

[Navigate to header: error](https://docs.kraken.com/api-reference/market-data/get-ohlc-data#response-error)

error

string\\[\\]

Kraken API error

Was this page helpful?

YesNo

 {\"docsConfig\":{\"theme\":\"mint\",\"$schema\":\"https://mintlify.com/docs.json\",\"name\":\"Kraken Developers\",\"colors\":{\"primary\":\"#101114\",\"light\":\"#FFFFFF\",\"dark\":\"#101114\"},\"logo\":{\"light\":\"https://mintcdn.com/kraken/opwCJHYUnRFWd1O3/logo/light.svg?fit=max\\\\u0026auto=format\\\\u0026n=opwCJHYUnRFWd1O3\\\\u0026q=85\\\\u0026s=6be2f97a23f9a7aa6ef071ae334cc89c\",\"dark\":\"https://mintcdn.com/kraken/opwCJHYUnRFWd1O3/logo/dark.svg?fit=max\\\\u0026auto=format\\\\u0026n=opwCJHYUnRFWd1O3\\\\u0026q=85\\\\u0026s=97e079a88bc1e9f156ed533a5f9d5d05\"},\"favicon\":\"https://mintcdn.com/kraken/qRZxIUN3tXcpjqG0/favicon.svg?fit=max\\\\u0026auto=format\\\\u0026n=qRZxIUN3tXcpjqG0\\\\u0026q=85\\\\u0026s=1215f433d712b5e667fd4e7599391422\",\"api\":{\"examples\":{\"languages\":\\[\"curl\",\"python\",\"javascript\",\"go\"\\]}},\"appearance\":{\"default\":\"dark\",\"strict\":false},\"navbar\":{\"primary\":{\"type\":\"button\",\"label\":\"Get API key\",\"href\":\"https://pro.kraken.com/app/settings/api\"}},\"footer\":{\"socials\":{\"x\":\"https://x.com/krakenfx\",\"github\":\"https://github.com/krakenfx\",\"linkedin\":\"https://linkedin.com/company/kraken-exchange\"}},\"contextual\":{\"options\":\\[\"copy\",\"view\",\"download-spec\",\"chatgpt\",\"claude\",\"perplexity\",\"mcp\",\"cursor\",\"vscode\"\\],\"display\":\"header\"},\"styling\":{\"latex\":false},\"navigation\":{\"global\":{},\"pages\":\\[\\]}},\"deployment\":{\"deploymentMetadataValue\":{\"subdomain\":\"kraken\",\"hasAudioNarration\":false,\"actualSubdomain\":\"kraken\",\"customDomains\":\\[\"docs.kraken.com\"\\],\"gitSource\":{\"type\":\"gitlab\",\"owner\":\"eng-devs\",\"repo\":\"kraken-api-docs\",\"hostUrl\":\"https://roshi-korin.honeycrypt.com\",\"projectId\":28500,\"deployBranch\":\"main\",\"contentDirectory\":\"\",\"i
[truncated: showing 8192 of 103855 bytes]

</cursor_untrusted_data_1337