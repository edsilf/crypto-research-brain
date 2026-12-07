---
date: 2026-12-03
topic: AMENDMENT (multiple-comparison family) to PREREG-2026-12-03-backup-pulse-scaled.md
parent_prereg: raw/research/backup-pulse-scaled/PREREG-2026-12-03-backup-pulse-scaled.md
parent_sha256: a960772f504d0ee0f2a5dcbe38a75706b5dc6ff29de0f3bedb70273204272dd2
also_read_with: amendment-20261203-2242-COST (beff8a85f119e1e2f144d3188ec4503bbfd8087bdecff5ae48b62527f292f91d); amendment-20261203-2243-LOGGER (bac8f95691b50d5df23eafc66fc2f18ae60911efa7ad164fa550a33828f24d5b)
author: Backup Crypto Researcher
written: 2026-12-03 22:48 MST. No calibration or holdout metric computed; the live logger has run ~4 min and its data has been checked only for growth and bid<ask.
status: FROZEN at logging time. The parent prereg is not edited.
---

# Holm family declaration
1. **One Holm family per venue.** For each venue (Binance.US, Coinbase, Kraken) the family is that venue's primary holdout tests: V1 (rush-order veto), P1 (forced-flow pause), P2 (VPIN pause), each on the pre-stated pooled BTC+ETH+SOL vs USD set. That is m = 3 tests per family, with Holm step-down at familywise alpha 0.01 (the parent's p < 0.01), and |t| > 3 still required for V1.
2. A venue's result supports a claim **only for that venue**. Binance.US is the execution venue; Coinbase and Kraken are proxies.
3. **Claims across more than one venue.** If support is to be claimed for more than one venue (e.g. "works on Binance.US and Coinbase", or any pooled cross-venue statement), the cross-venue family must be declared in a new dated, hashed amendment **before any holdout metric is computed**. It must list the venues and tests, with m = 3 x number of venues and Holm across all of them. Without such an amendment, no cross-venue claim may be made, and per-venue results are reported side by side, each under its own family.
4. Extension and extra pairs (LOGGER amendment) and the Binance.US USDT view are outside every Holm family. They are descriptive only and never claimed.
5. Underpowered tests (parent power rule) stay in their family with p = 1 for the Holm ordering.
