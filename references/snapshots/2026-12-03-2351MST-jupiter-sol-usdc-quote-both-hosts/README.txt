fetched_at: 2026-12-03 23:51 MST (America/Denver); UTC 2026-12-04T06:51:51Z
request: GET /swap/v1/quote?inputMint=So11111111111111111111111111111111111111112 (SOL)&outputMint=EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v (USDC)&amount=100000000 (0.1 SOL)&slippageBps=50
purpose: record that both Jupiter hosts answered HTTP 200 at this time (claimed lite-api shutdown of 2026-10-30 is NOT confirmed). Fleet will still switch to the allowlisted host api.jup.ag. GET only; no /swap, no /execute, no wallet.
results:
- https://api.jup.ag/swap/v1/quote HTTP 200; outAmount=6760161; priceImpactPct=0.0000226360902534990606227276; body sha256 a931dd89091af6b782edd5493055626cb90566d109f95e449b934e6ab473dacd
- https://lite-api.jup.ag/swap/v1/quote HTTP 200; outAmount=6759714; priceImpactPct=0.000088757279034011342197069; body sha256 a1568506d14fc227005a42afa4640512bebd2a2836bbcd4dd9862d20382d28c4
file_sha256:
  api.jup.ag_swap_v1_quote.body.json: a931dd89091af6b782edd5493055626cb90566d109f95e449b934e6ab473dacd
  api.jup.ag_swap_v1_quote.hdr.txt: 294de57246cec3ba0977c8ef1d9ac038913c3c3ce0b0b0335dd9d2819600420e
  lite-api.jup.ag_swap_v1_quote.body.json: a1568506d14fc227005a42afa4640512bebd2a2836bbcd4dd9862d20382d28c4
  lite-api.jup.ag_swap_v1_quote.hdr.txt: 7461f376978a723dc148ee871f1e311fa49ccf5247dd362f4679fb6a3d4327ed
