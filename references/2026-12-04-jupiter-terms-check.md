# Terms check: Jupiter Terms of Use (US / jurisdiction availability of the interface, Protocol, and API)
Written 2026-12-04 23:58 MST (America/Denver, box clock) by the Crypto Researcher, for the Owner via Lead Brain (follow-up 23:53 MST). Research only: no account, no sign-in, no purchase, no trade, no message, no Firecrawl. Raw copies of the pages and the official Word files are in [2026-12-04-jupiter-terms-check-data/](2026-12-04-jupiter-terms-check-data/).

**Verdict.** US persons, including a person in the Owner's jurisdiction, are prohibited from using the Jupiter **Interface** (the website at https://jup.ag) and the Jupiter **Mobile App**. The official Terms name "the United States" in the Prohibited Localities clause, with no the Owner's jurisdiction exception and a ban on using a VPN to get around the list. The same clause is in the 21 January 2025 Terms of Use file, the live docs pages read today, and the Mobile Terms (last updated 21 September 2024).

The Terms distinguish the **Interface** (what they govern) from the **Protocol** (open-source software "deployed in a permissionless manner"). They do not, by themselves, grant or deny a right to call the on-chain program without the Interface.

The public **quote API** used for the team's 2026-12-03 cost measurements is under a separate SDK & API License Agreement (file dated 16 October 2025). That license incorporates the Terms of Use and says the license prevails if the two conflict. The license text itself has no United States locality ban, and also has no clause that authorizes US use. A keyless GET quote is not the same thing as using the jup.ag Interface, but it is not a green light for a the Owner's jurisdiction user to swap on Jupiter. Those measurements stay RESEARCH-ONLY. See [2026-12-04-jupiter-research-only-flag.md](2026-12-04-jupiter-research-only-flag.md).

## 1. What was read (date: 2026-12-04, about 23:53–23:56 MST)
| Document | URL | Last-updated date as published | How read |
|---|---|---|---|
| Terms of Use (user docs; "governing access to and use of the Jupiter interface at jup.ag") | https://docs.jup.ag/user-docs/legal/terms-of-use and the `.md` sibling | **No last-updated date on the page.** | WebFetch + curl, HTTP 200 |
| Terms of Use (developer docs; card links to the official file) | https://developers.jup.ag/docs/legal/terms-of-use and the `.md` sibling | **No last-updated date on the page.** | WebFetch + curl, HTTP 200 |
| Official Terms of Use file (the "Terms of Use File" card on the developer page) | https://github.com/jup-ag/docs/blob/main/static/files/legal/terms-of-use-21-january-2025.docx (raw: `.../raw/main/static/files/legal/terms-of-use-21-january-2025.docx`) | Filename date **21 January 2025**. The body of the Word file has no "Last Updated" line. | curl, HTTP 200, 20,817 bytes; text extracted from the .docx |
| Terms of Use — Jupiter Mobile | https://jup.ag/mobile/terms | **Last Updated: 21 September 2024** | WebFetch, HTTP 200 |
| SDK & API License Agreement | https://developers.jup.ag/docs/legal/sdk-api-license-agreement ; official file https://github.com/jup-ag/docs/blob/main/static/files/legal/sdk-and-api-license-agreement-16-october-2025.docx | Filename date **16 October 2025**. The body has no "Last Updated" line. | WebFetch of the docs page + curl of the .docx |
| Legal index | https://developers.jup.ag/docs/legal | n/a | WebSearch / docs index |

There is no separate "prohibited jurisdictions" page. The list sits inside section 1 (Eligibility) of the Terms, under the heading "Prohibited Localities." https://jup.ag/terms and https://jup.ag/terms-of-use returned HTTP 404 on 2026-12-04.

The 21 January 2025 Word file is treated as the official dated Terms of Use for the Interface. The live HTML on docs.jup.ag and developers.jup.ag carries the same Prohibited Localities paragraph (minor typographic differences only). The docs.jup.ag page opens with a Panama registered address and says the Interface is "made available for use," without naming Block Raccoon S.A. in the first sentence; the Word file and the developers page name Block Raccoon S.A. as the party that makes the Interface available. That difference does not change the United States ban.

## 2. Exact clauses (official Word file, 21 January 2025, read 2026-12-04 23:54 MST)
Quotes below are from `terms-of-use-21-january-2025.docx` after decoding the Word XML (HTML entities such as `&quot;` rendered as `"`). Emphasis is not in the source.

**Scope: the Terms govern the Interface, and the Interface is distinct from the Protocol.**

> Jupiter, https://jup.ag, a website-hosted user interface (the "Interface") made available by Block Raccoon S.A.
>
> The Interface is a visual representation of Jupiter protocol (the "Protocol") which comprises open source software deployed in a permissionless manner by Block Raccoon S.A. The Interface provides an interface which allows users to view and administer their interactions with the Protocol.
>
> These Terms of Use and any terms and conditions incorporated herein by reference (collectively, the "Terms") govern your access to and use of the Interface.

**Restricted / prohibited persons (Eligibility / sanctions representation).**

> By using or accessing the Interface, you represent to us that you are not subject to sanctions or otherwise designated on any list of prohibited or restricted parties or excluded or denied persons, including but not limited to the lists maintained by the United Nations Security Council, the European Union or its Member States, or any other government authority.

**Geographic limit on the Interface, immediately before Prohibited Localities.**

> We make no representations or warranties that the information, products, or services provided through our Interface, are appropriate for access or use in other jurisdictions. You are not permitted to access or use our Interface in any jurisdiction or country if it would be contrary to the law or regulation of that jurisdiction or if it would subject us to the laws of, or any registration requirement with, such jurisdiction. We reserve the right to limit the availability of our Interface to any person, geographic area, or jurisdiction, at any time and at our sole and absolute discretion.

**Prohibited Localities (the United States is named).**

> Prohibited Localities. Jupiter does not interact with digital wallets located in, established in, or a resident of the United States, the Republic of China, Singapore, Myanmar (Burma), Cote D'Ivoire (Ivory Coast), Cuba, Crimea and Sevastopol, Democratic Republic of Congo, Iran, Iraq, Libya, Mali, Nicaragua, Democratic People’s Republic of Korea (North Korea), Somalia, Sudan, Syria, Yemen, Zimbabwe or any other state, country or region that is subject to sanctions enforced by the United States, the United Kingdom or the European Union. You must not use any software or networking techniques, including use of a Virtual Private Network (VPN) to modify your internet protocol address or otherwise circumvent or attempt to circumvent this prohibition.

**Non-circumvention.**

> Non-Circumvention. You agree not to access the Interface using any technology for the purposes of circumventing these Terms.

**Access may be disabled if eligibility fails.**

> We reserve the right to disable access to the Interface at any time in the event of any breach of the Terms, including without limitation, if we, in our sole discretion, believe that you, at any time, fail to satisfy the eligibility requirements set forth in the Terms. Further, we reserve the right to limit or restrict access to the Interface by any person or entity, or within any geographic area or legal jurisdiction, at any time and at our sole discretion.

**Non-custodial nature (Interface and Protocol named together, still not a grant of Interface access).**

> Non-custodial nature of Interface and Protocol
> The Interface and Protocol are non-custodial in nature, therefore neither holds or controls your digital assets. [...] We neither own nor control your selected electronic wallet service, the relevant blockchain network, or any other third party site, product, or service that you might access, visit, or use for the purpose of enabling you to utilise the Interface or the Protocol.

The Mobile Terms at https://jup.ag/mobile/terms (Last Updated: 21 September 2024) use "the App" in place of "the Interface," state that Block Raccoon S.A. operates the mobile application and the website https://jup.ag, and repeat the same Prohibited Localities paragraph, including "the United States" and the VPN ban. Read 2026-12-04 ~23:54 MST.

## 3. Interface vs Protocol vs API
- **Interface (jup.ag) and Mobile App:** not usable by US persons, including jurisdiction residents. Official, quoted above. the Owner's jurisdiction is not named separately; it is inside "the United States."
- **Protocol:** described as open-source software deployed "in a permissionless manner." The Terms "govern your access to and use of the Interface," not the Protocol as a standalone program. This note does not try to decide what a person may do with the on-chain program without the Interface.
- **API / SDK:** the 16 October 2025 license covers "the Jupiter Application Programming Interface ('API') and a Software Development Kit ('SDK')" available through the developer portal. It "also incorporates Jupiter's Terms of Service and Privacy Policy" (the docs page says Terms of Use; the Word file links https://dev.jup.ag/legal/terms-of-use). "In the event of any conflict between this Agreement and the Terms of Service or Privacy Policy, the provisions of this Agreement shall prevail." The license has no United States prohibited-localities clause of its own. It requires the licensee not to be on OFAC lists and to screen wallets, which is a sanctions rule, not a US-residency rule. The team's 2026-12-03 measurements were keyless GET quotes (`/swap/v1/quote` or `/swap/v2/order`), not `/execute` and not a signed swap. Those numbers remain usable as research on quoted costs. They do not make Jupiter a venue a person in the Owner's jurisdiction can use.

## 4. What this does not decide
- Whether calling a public quote endpoint from a US IP, without a wallet, breaches the Terms or the API license. The Interface ban is clear; the API license is silent on US residency.
- Whether using some other front end to talk to the Protocol is allowed. Not researched here, and not a path this note recommends.
