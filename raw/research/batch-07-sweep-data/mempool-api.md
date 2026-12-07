## Documentation

- [FAQ](https://mempool.space/docs/faq)
- [API - REST](https://mempool.space/docs/api/rest)
- [API - WebSocket](https://mempool.space/docs/api/websocket)
- [API - Electrum RPC](https://mempool.space/docs/api/electrs)

Get higher API limits with Mempool Enterprise®

[More Info](https://mempool.space/enterprise)

General

GET Difficulty Adjustment

GET Price

GET Historical Price

Addresses

GET Address

GET Address Transactions

GET Address Transactions Chain

GET Address Transactions Mempool

GET Address UTXO

GET Address Validation

Blocks

GET Block

GET Block (v1)

GET Block Header

GET Block Height

GET Block Timestamp

GET Block Raw

GET Block Status

GET Block Tip Height

GET Block Tip Hash

GET Block Transaction ID

GET Block Transaction IDs

GET Block Transactions

GET Blocks

GET Blocks (v1)

GET Blocks (Bulk)

Mining

GET Mining Pools

GET Mining Pool

GET Mining Pool Hashrates

GET Mining Pool Hashrate

GET Mining Pool Blocks

GET Hashrate

GET Difficulty Adjustments

GET Reward Stats

GET Block Fees

GET Block Rewards

GET Block Feerates

GET Block Feerates (Precise)

GET Block Sizes and Weights

GET Block Predictions

GET Block Audit Score

GET Blocks Audit Scores

GET Block Audit Summary

Fees

GET Mempool Blocks Fees

GET Recommended Fees

GET Recommended Fees (Precise)

Mempool

GET Mempool

GET Mempool Transaction IDs

GET Mempool Recent

GET Mempool RBF Transactions

GET Mempool Full RBF Transactions

Transactions

GET Children Pay for Parent

GET Transaction

GET Transaction Hex

GET Transaction Merkleblock Proof

GET Transaction Merkle Proof

GET Transaction Outspend

GET Transaction Outspends

GET Transaction Raw

GET Transaction RBF Timeline

GET Transaction Status

GET Transaction Times

POST Transaction

Lightning

GET Network Stats

GET Nodes/Channels

GET Nodes in Country

GET Node Stats Per Country

GET ISP Nodes

GET Node Stats Per ISP

GET Top 100 Nodes

GET Top 100 Nodes by Liquidity

GET Top 100 Nodes by Connectivity

GET Top 100 Oldest Nodes

GET Node Stats

GET Historical Node Stats

GET Channel

GET Channels from TXID

GET Channels from Node Pubkey

GET Channel Geodata

GET Channel Geodata for Node

Accelerator (Public)

POST Calculate Estimated Costs

POST Generate Acceleration Invoice

GET Pending Accelerations

GET Acceleration History

GET Acceleration Stats

Accelerator (Authenticated)

POST Top-up Accelerator Credits

GET Credits Top-up History

GET Available Credit Balance

POST Accelerate A Transaction

POST Cancel Acceleration (Pro)

POST Auto-Accelerate A Transaction (Pro)

GET Auto-Acceleration History (Pro)

POST Cancel Auto-Acceleration (Pro)

GET User Acceleration History

Get higher API limits with Mempool Enterprise®

No Thanks [More Info](https://mempool.space/enterprise)

Below is a reference for the Bitcoin REST API service.

Note that we enforce rate limits. If you exceed these limits, you will get an HTTP 429 error. If you repeatedly exceed the limits, you may be banned from accessing the service altogether. Consider an [enterprise sponsorship](https://mempool.space/enterprise) if you need higher API limits.

### General

GET Difficulty Adjustment general

Endpoint

[GET /api/v1/difficulty-adjustment](https://mempool.space/api/v1/difficulty-adjustment)

Description

Returns details about difficulty adjustment.

- [cURL](https://mempool.space/)
- [CommonJS](https://mempool.space/)
- [ES Module](https://mempool.space/)

Code Example

```
curl -sSL \"https://mempool.space/api/v1/difficulty-adjustment\"
```

Response

```
{
  progressPercent: 44.397234501112074,
  difficultyChange: 98.45932018381687,
  estimatedRetargetDate: 1627762478
[... lines 3-20 omitted (18 lines, 115299 bytes; the full text is 58 lines, 121272 bytes). Full text: [agent-store]/assets/01M8ZSTA4BWJ7G6MFYB8GNZ8HV.txt. To see more, Read that file with offset 3 and limit 18, or Read [agent-store]/assets/01M8ZSTA4BWJ7G6MFYB8GNZ8HV.txt#find=<text> to find where a string appears; grep -n on it with Shell also works; fetch only the part you need, in the same step as your next tool call if you can. ...]
    "title": "REST API - mempool - Bitcoin Explorer",
    "og:image": "https://mempool.space/resources/previews/mempool-space-preview.jpg",
    "og:description": "Documentation for the mempool.space REST API service: get info on addresses, transactions, blocks, fees, mining, the Lightning network, and more.",
    "twitter:image": "https://mempool.space/resources/previews/mempool-space-preview.jpg",
    "apple-mobile-web-app-capable": "yes",
    "mobile-web-app-capable": "yes",
    "theme-color": "#1d1f31",
    "msapplication-TileColor": "#000000",
    "og:meta:ready": "ready",
    "og:image:width": "1000",
    "og:title": "REST API",
    "favicon": "https://mempool.space/resources/favicons/favicon-32x32.png",
    "scrapeId": "[agent-id]",
    "sourceURL": "https://mempool.space/docs/api/rest",
    "url": "https://mempool.space/docs/api/rest",
    "statusCode": 200,
    "contentType": "text/html",
    "proxyUsed": "basic",
    "cacheState": "hit",
    "cachedAt": "2026-12-03T21:56:50.446Z",
    "creditsUsed": 1,
    "concurrencyLimited": false
  },
  "agent_hints": [
    "This site has a structured-data provider (mempool-space). To get typed records instead of page text, read its capabilities with alexandria_library_search {\"command\":\"cat /library/*/mempool-space/README.md\"}, then call alexandria_library_read {\"calls\":[{\"provider\":\"mempool-space\",\"capability\":\"<capability>\",\"options\":{...}}]}."
  ],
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
{"markdown":"## Documentation

- [FAQ](https://mempool.space/docs/faq)
- [API - REST](https://mempool.space/docs/api/rest)
- [API - WebSocket](https://mempool.space/docs/api/websocket)
- [API - Electrum RPC](https://mempool.space/docs/api/electrs)

Get higher API limits with Mempool Enterprise®

[More Info](https://mempool.space/enterprise)

General

GET Difficulty Adjustment

GET Price

GET Historical Price

Addresses

GET Address

GET Address Transactions

GET Address Transactions Chain

GET Address Transactions Mempool

GET Address UTXO

GET Address Validation

Blocks

GET Block

GET Block (v1)

GET Block Header

GET Block Height

GET Block Timestamp

GET Block Raw

GET Block Status

GET Block Tip Height

GET Block Tip Hash

GET Block Transaction ID

GET Block Transaction IDs

GET Block Transactions

GET Blocks

GET Blocks (v1)

GET Blocks (Bulk)

Mining

GET Mining Pools

GET Mining Pool

GET Mining Pool Hashrates

GET Mining Pool Hashrate

GET Mining Pool Blocks

GET Hashrate

GET Difficulty Adjustments

GET Reward Stats

GET Block Fees

GET Block Rewards

GET Block Feerates

GET Block Feerates (Precise)

GET Block Sizes and Weights

GET Block Predictions

GET Block Audit Score

GET Blocks Audit Scores

GET Block Audit Summary

Fees

GET Mempool Blocks Fees

GET Recommended Fees

GET Recommended Fees (Precise)

Mempool

GET Mempool

GET Mempool Transaction IDs

GET Mempool Recent

GET Mempool RBF Transactions

GET Mempool Full RBF Transactions

Transactions

GET Children Pay for Parent

GET Transaction

GET Transaction Hex

GET Transaction Merkleblock Proof

GET Transaction Merkle Proof

GET Transaction Outspend

GET Transaction Outspends

GET Transaction Raw

GET Transaction RBF Timeline

GET Transaction Status

GET Transaction Times

POST Transaction

Lightning

GET Network Stats

GET Nodes/Channels

GET Nodes in Country

GET Node Stats Per Country

GET ISP Nodes

GET Node Stats Per ISP

GET Top 100 Nodes

GET Top 100 Nodes by Liquidity

GET Top 100 Nodes by Connectivity

GET Top 100 Oldest Nodes

GET Node Stats

GET Historical Node Stats

GET Channel

GET Channels from TXID

GET Channels from Node Pubkey

GET Channel Geodata

GET Channel Geodata for Node

Accelerator (Public)

POST Calculate Estimated Costs

POST Generate Acceleration Invoice

GET Pending Accelerations

GET Acceleration History

GET Acceleration Stats

Accelerator (Authenticated)

POST Top-up Accelerator Credits

GET Credits Top-up History

GET Available Credit Balance

POST Accelerate A Transaction

POST Cancel Acceleration (Pro)

POST Auto-Accelerate A Transaction (Pro)

GET Auto-Acceleration History (Pro)

POST Cancel Auto-Acceleration (Pro)

GET User Acceleration History

Get higher API limits with Mempool Enterprise®

No Thanks [More Info](https://mempool.space/enterprise)

Below is a reference for the Bitcoin REST API service.

Note that we enforce rate limits. If you exceed these limits, you will get an HTTP 429 error. If you repeatedly exceed the limits, you may be banned from accessing the service altogether. Consider an [enterprise sponsorship](https://mempool.space/enterprise) if you need higher API limits.

### General

GET Difficulty Adjustment general

Endpoint

[GET /api/v1/difficulty-adjustment](https://mempool.space/api/v1/difficulty-adjustment)

Description

Returns details about difficulty adjustment.

- [cURL](https://mempool.space/)
- [CommonJS](https://mempool.space/)
- [ES Module](https://mempool.space/)

Code Example

```
curl -sSL \"https://mempool.space/api/v1/difficulty-adjustment\"
```

Response

```
{
  progressPercent: 44.397234501112074,
  difficultyChange: 98.45932018381687,
  estimatedRetargetDate: 1627762478,
  remainingBlocks: 1121,
  remainingTime: 665977,
  previousRetarget: -4.807005268478962,
  nextRetargetHeight: 741888,
  timeAvg: 302328,
  adjustedTimeAvg: 302328,
  timeOffset: 0
}
```

GET Price general

Endpoint

[GET /api/v1/prices](https://mempool.space/api/v1/prices)

Description

Returns bitcoin latest price denominated in main currencies.

- [cURL](https://mempool.space/)

Code Example

```
curl -sSL \"https://mempool.space/api/v1/prices\"
```

Response

```
{
  time: 1703252411,
  USD: 43753,
  EUR: 40545,
  GBP: 37528,
  CAD: 58123,
  CHF: 37438,
  AUD: 64499,
  JPY: 6218915
}
```

GET Historical Price general

Endpoint

[GET /api/v1/historical-price?currency=EUR&timestamp=1500000000](https://mempool.space/api/v1/historical-price?currency=EUR&timestamp=1500000000)

Description

Returns bitcoin historical price denominated in main currencies. Available query parameters: `currency`, `timestamp`. If no parameter is provided, the full price history for all currencies is returned.

- [cURL](https://mempool.space/)

Code Example

```
curl -sSL \"https://mempool.space/api/v1/historical-price?currency=EUR&timestamp=1500000000\"
```

Response

```
{
  prices: [\\
    {\\
      \"time\": 1499904000,\\
      \"EUR\": 1964,\\
      \"USD\": 2254.9\\
    }\\
  ],
  exchangeRates: {
    \"USDEUR\": 0.92,
    \"USDGBP\": 0.78,
    \"USDCAD\": 1.36,
    \"USDCHF\": 0.89,
    \"USDAUD\": 1.53,
    \"USDJPY\": 149.48
  }
}
```

### Addresses

GET Address addresses

Endpoint

[GET /api/address/:address](https://mempool.space/api/address/1wiz18xYmhRX6xStj2b9t1rwWX4GKUgpv)

Description

Returns details about an address. Available fields: `address`, `chain_stats`, and `mempool_stats`. `chain_stats` and `mempool_stats` each contain an object with `tx_count`, `funded_txo_count`, `funded_txo_sum`, `spent_txo_count`, and `spent_txo_sum`.

- [cURL](https://mempool.space/)
- [CommonJS](https://mempool.space/)
- [ES Module](https://mempool.space/)

Code Example

```
curl -sSL \"https://mempool.space/api/address/1wiz18xYmhRX6xStj2b9t1rwWX4GKUgpv\"
```

Response

```
{
  address: \"1wiz18xYmhRX6xStj2b9t1rwWX4GKUgpv\",
  chain_stats: {
    funded_txo_count: 5,
    funded_txo_sum: 15007599040,
    spent_txo_count: 5,
    spent_txo_sum: 15007599040,
    tx_count: 7
  },
  mempool_stats: {
    funded_txo_count: 0,
    funded_txo_sum: 0,
    spent_txo_count: 0,
    spent_txo_sum: 0,
    tx_count: 0
  }
}
```

GET Address Transactions addresses

Endpoint

[GET /api/address/:address/txs](https://mempool.space/api/address/1wiz18xYmhRX6xStj2b9t1rwWX4GKUgpv/txs)

Description

Get transaction history for the specified address/scripthash, sorted with newest first. Returns up to 50 mempool transactions plus the first 25 confirmed transactions. You can request more confirmed transactions using an `after_txid` query parameter.

- [cURL](https://mempool.space/)
- [CommonJS](https://mempool.space/)
- [ES Module](https://mempool.space/)

Code Example

```
curl -sSL \"https://mempool.space/api/address/1wiz18xYmhRX6xStj2b9t1rwWX4GKUgpv/txs\"
```

Response

```
[\\
  {\\
    txid: \"dba43fd04b7ae3df8e5b596f2e7fab247c58629d622e3a5213f03a5a09684430\",\\
    version: 1,\\
    locktime: 0,\\
    vin: [ [Object] ],\\
    vout: [ [Object], [Object] ],\\
    size: 255,\\
    weight: 1020,\\
    fee: 10000,\\
    status: {\\
      confirmed: true,\\
      block_height: 326148,\\
      block_hash: \"00000000000000001e4118adcfbb02364bc13c41c210d8811e4f39aeb3687e36\",\\
      block_time: 1413798020\\
    }\\
  },\\
  ...\\
]
```

GET Address Transactions Chain addresses

Endpoint

[GET /api/address/:address/txs/chain](https://mempool.space/api/address/1wiz18xYmhRX6xStj2b9t1rwWX4GKUgpv/txs/chain)

Description

Get confirmed transaction history for the specified address/scripthash, sorted with newest first. Returns 25 transactions per page. More can be requested by specifying the last txid seen by the previous query.

- [cURL](https://mempool.space/)
- [CommonJS](https://mempool.space/)
- [ES Module](https://mempool.space/)

Code Example

```\
[truncated: showing 8192 of 120946 bytes]

</cursor_untrusted_data_1337