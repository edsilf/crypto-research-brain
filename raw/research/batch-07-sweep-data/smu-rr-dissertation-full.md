Singapor Singapore Management Univ e Management University ersity

# Institutional K Institutional Knowledge at Singapor nowledge at Singapore Management Univ e Management University ersity

Dissertations and Theses Collection (Open Dissertations and Theses Access)

5-2026

# Bitcoin options risk-r Bitcoin options risk-reevversal pr ersal predictability edictability

Meng Hwee NEO Singapore Management University, [email redacted]

Follow this and additional works at: [https://ink.library.smu.edu.sg/etd_coll](https://ink.library.smu.edu.sg/etd_coll) Part of the Finance Commons, and the Finance and Financial Management Commons

Citation Citation NEO, Meng Hwee. Bitcoin options risk-reversal predictability. (2026). 1-71. AAvvailable at: ailable at: [https://ink.library.smu.edu.sg/etd_coll/887](https://ink.library.smu.edu.sg/etd_coll/887)

This PhD Dissertation is brought to you for free and open access by the Dissertations and Theses at Institutional Knowledge at Singapore Management University. It has been accepted for inclusion in Dissertations and Theses Collection (Open Access) by an authorized administrator of Institutional Knowledge at Singapore Management University. For more information, please email [email redacted].

---

# BITCOIN OPTIONS RISK-REVERSAL PREDICTABILITY

NEO MENG HWEE

# SINGAPORE MANAGEMENT UNIVERSITY

---

Bitcoin Options Risk-Reversal Predictability

Neo Meng Hwee

Submitted to Lee Kong Chian School of Business
in partial fulfilment of the requirements for the
Degree of Doctor of Philosophy in Business (General Management)

##### Dissertation Committee:

HU Jianfeng (Supervisor/Chair)
Associate Professor of Finance
Singapore Management University

SUN Jian
Assistant Professor of Finance
Singapore Management University

YU Shihao
Assistant Professor of Finance
Singapore Management University

LUO Xingguo
Professor of Finance
Zhejiang University

Singapore Management University
2026

Copyright (2026) Neo Meng Hwee

---

I hereby declare that this dissertation is my original work and it has been
written by me in its entirety. I have duly acknowledged all the sources of
information, which have been used in this dissertation.

This dissertation has also not been submitted for any degree in any university
previously.

Neo Meng Hwee

May 7, 2026

---

# Bitcoin Options Risk-Reversal Predictability

Neo Meng Hwee

#### Abstract

This dissertation examines whether Bitcoin options risk-reversal (RR) spreads
predict future Bitcoin returns, using daily Deribit data from April 2021 to December 2025 (1,723 observations).
In the primary 25-delta, 90-day specification, the RR coefficient is significant at the 1% level in a thirteen-variable baseline regression with Newey–West
standard errors. Robustness tests across all available delta–tenor specifications
show statistically significant RR coefficients in the majority of configurations,
concentrating in the 30–180-day maturity band.
The butterfly spread (BF) also predicts returns. Both remain significant after
controls are added: the RR *t*-statistic increases from 1.91 (univariate) to 3.73
(full baseline), and the BF *t*-statistic increases from 2.13 (univariate) to 2.34
(full baseline).
Forward return block regressions show that the predictive effect is concentrated in the first day, with the cumulative regressor coefficient remaining positive and generally increasing through day one to six without reversal. This persistence pattern is more consistent with information content than with transient
liquidity or hedging effects.
The predictive signal attenuates after January 2024. In the pre-2024 period,
both RR and BF coefficients were highly significant at the 1% level. Post-2024,
the RR signal weakens to the 5% level and the BF signal becomes insignificant.
A Chow test provides evidence of a structural break (*F* = 1.76, *p* = 0.040) of
the regression parameters. Around the start of 2024, several significant developments coincided with changes in the structure of the crypto market: the approval
of spot Bitcoin ETFs by US regulators, a sustained Bitcoin bull market, and reg- ulatory changes associated with broader institutional acceptance of Bitcoin as
an investible asset class. These structural developments coincided with a deterioration of the BTC volatility smile predictive signals, a pattern consistent with
the adaptive markets hypothesis.

The findings extend options-implied return predictability to cryptocurrency
markets and provide empirical evidence consistent with the adaptive markets
hypothesis as Bitcoin markets institutionalise.

---

## Contents

**List of Tables v**
**List of Figures vi**
**Acknowledgments vii**
**1 Introduction 1**
1.1 Contributions to the Literature.................. 3
1.2 Organisation . . . . . ....................... 4
**2 Literature Review 5**
2.1 Options-Implied Information and Return Predictability..... 5
2.2 RR Spreads as a Predictor in FX and Equity Markets...... 7
2.3 Cryptocurrency Derivatives and Market Structure........ 8
2.4 Market Efficiency and Return Predictability........... 10
**3 Data and Methodology 12**
3.1 Data Sources........................... 12
3.2 Sample.............................. 13
3.3 Variable Construction . . . . . . . . . . . . . . ......... 14
3.3.1 Dependent Variable: Daily Log Return......... 14
3.3.2 RR Spread........................ 14
3.3.3 BF ............................. 15
3.3.4 Control Variables . . . . . . . . . . . . . . . . . . . . . 15

---

3.4 Observation Timing . ....................... 17
3.5 Econometric Framework..................... 17
3.5.1 Inference......................... 18
3.5.2 Model-Building Strategy . . . . . . . . . . . . . . . . . 19
3.5.3 Robustness Framework . . ................ 19
3.5.4 Other Diagnostic Tests.................. 20
3.6 Specification Diagnostics..................... 21
**4 Results 23**
4.1 Descriptive Statistics....................... 23
4.2 Correlation Matrix........................ 24
4.3 Main Regression Results..................... 25
4.3.1 Coefficient Interpretation: RR Innovation........ 26
4.4 Robustness Tests: RR Specifics and Return Horizons...... 27
4.5 Asymmetry: RR + vs RR− Decomposition........... 28
4.6 Persistence of RR Signal..................... 30
4.7 Interactions and State-Dependency . ............... 31
4.8 Regime Comparison: Pre-2024 vs Post-2024 . .......... 32
4.9 Out-of-Sample Evidence..................... 33
4.10 Summary of Findings . . . . . . . . . . . . . . . ........ 34
**5 Discussion 42**
5.1 Economic Interpretation..................... 42
5.2 Signal Attenuation and Market Efficiency............ 44
5.3 Limitations............................ 45
**6 Conclusion 47**
6.1 Summary of Contributions.................... 47
6.2 Future Research . . . . ...................... 48
**References 50**

---

##### AAppendix

A.1 Primary Specification Selection . .........
A.2 Lagged Return Sensitivity.............
A.3 RR Innovation Statistics.............
A.4 Full Robustness Grid...............
A.5 Daily Observation Time and Time-of-Day Robustness .
A.6 Rolling-Window Tail Classification . .......
A.7 Specification Diagnostics.............

........ 53
....... 54
........ 55
........ 56
..... 56
........ 57
........ 58

---

## List of Tables

3.1 Sample Composition by Year .. .. .. .. .. .. .. .. .. . 13
4.1 Descriptive Statistics: Baseline Variables (25D_90D). .. .. . 23
4.2 Pairwise Correlations: Baseline Variables.. .. .. .. .. .. 24
4.3 Predictive Regressions of Daily Bitcoin Returns on Risk-Reversal
Spread . . . . . . . . . .. .. .. .. .. .. .. ........ 36
4.4 Staged Coefficient Build-Up: β<sub>RR</sub> by Model Specification (25D_90D) 37
4.5 Robustness: t<sub>RR</sub> for Significant Specifications at Daily Horizon . 37
4.6 Asymmetric Decomposition of RR Signal (25D_90D, Daily). . 38
4.7 Signal Persistence by Forward Return Block .. .. .. .. .. . 38
4.8 Interaction Effects and State-Dependency (25D_90D, Daily). . 39
4.9 Regime Comparison: Pre-2024 vs Post-2024 Subsamples . .. . 40
4.10 Chow Test: Structural Break at January 2024 (25D_90D, Daily) 40
4.11 Regime Boundary Sensitivity: Alternative Cutoff Dates (25D_90D,
Daily)........... .. .. .. .. .. .. ........ 41
4.12 Out-of-Sample *R²:* Univariate RR Model (25D_90D, Daily). . 41
4.13 Cumulative OOS *R²:* Pre-2024 vs Post-2024 Prediction Months 41
A.1 Sensitivity of Baseline Model to Lagged Daily Returns (25D_90D) 54
A.2 RR Innovation: Descriptive Statistics and Economic Significance 55
A.3 Full Robustness Grid: t<sub>RR</sub> (14 Specifications, Daily Horizon) . . 56
A.4 Baselinet<sub>RR</sub> Distribution Across 24 Daily Starting Hours (25D_90D) 57
A.5 Rolling-Window Tail Classification: Sensitivity to Window Size 58

$$
R^{2}
$$

$$
t_{RR}
$$

$$
t_{RR}
$$

---

A.6 Specification Diagnostics (25D_90D, Daily, Full Sample) . .. . 59

v

---

## List of Figures

4.1 Baseline t<sub>RR</sub> at each of 24 daily starting hours. 23 of 24 bars exceed the 5% significance threshold (dashed line). Red = primary
specification (03:00 UTC).....................

$$
t_{RR}
$$

4.2 Cumulative OOS *R²* over time (univariate RR model, daily frequency at 03:00 UTC). Positive cumulative *R²* indicates outof-sample predictive content. Early months (2022) show high
variance due to small cumulative prediction samples.. .. .. . 34

$$
R^{2}
$$

$$
R^{2}
$$

29

---

## Acknowledgments

I am deeply grateful to Professor Hu Jianfeng, my supervisor, for his patient and
attentive guidance throughout this research. His willingness to engage with the
work at every stage, from its earliest exploratory phases through the refinement
of the final framework, has shaped both the substance of this dissertation and
my development as a researcher. I benefited immensely from his thoughtful
critique, his insistence on careful exposition, and his generosity with time over
the many years of this project. Whatever merit this work possesses owes much
to his supervision.

I also thank the other members of my dissertation committee, Professor Sun
Jian, Professor Yu Shihao, and Professor Luo Xingguo, for their feedback and
suggestions, which strengthened the final manuscript.

Finally, to my wife, thank you for your patience throughout this long research process, and to my children, thank you for your understanding. This
work would not have been possible without the quiet support of my family.

---

## Chapter 1

## Introduction

Derivatives markets embed forward-looking information. Informed traders, seeking leverage and limited downside, preferentially trade options rather than spot,
so that options prices tend to lead subsequent movements in the underlying [1,2].
In equity markets, option-derived measures (e.g. volatility smirk, put–call ratios
and implied volatility spreads) predict future stock returns in both the crosssection and time series [3,4]. Whether a similar channel operates in cryptocurrency markets, where options trading has expanded rapidly but remains concentrated among a small set of participants on a dominant exchange, remains an
open empirical question.

This dissertation examines whether Bitcoin options risk-reversal (RR) spreads
(i.e. the difference in implied volatility between out-of-the-money (OTM) calls
and puts at matched deltas) predict future Bitcoin returns. The RR spread is
a standard measure of directional sentiment, widely used in foreign exchange
(FX) markets [5] and increasingly cited in institutional cryptocurrency research.
A positive RR indicates that upside exposure is priced more richly than downside protection, reflecting net bullish positioning among options traders. If these
traders possess information not yet incorporated into spot prices, the RR spread
should predict subsequent returns.

Using daily Bitcoin options data from Deribit spanning April 2021 to De- cember 2025 (1,723 observations), we find support for this hypothesis. In the
primary specification (25-delta, 90-day tenor), the RR coefficient is significant
at the 1% level (*t* = 3.73) in a thirteen-variable baseline regression, with the
model explaining 3.01% of daily return variation.

The analysis yields six additional findings.

*The butterfly spread (BF) also predicts returns.* BF measures symmetric
OTM volatility premia and is itself a significant predictor of daily returns (*t* =
2.13 in a univariate regression). In the full baseline, BF remains significant (*t* =
2.34). The RR *t*-statistic increases from 1.91 (univariate) to 2.51 (with BF) to
3.73 (full baseline) as controls are added.

*The signal is robust across specifications.* At the daily horizon, 10 of 14
delta–maturity configurations yield RR coefficients significant at the 5% level.
Significance concentrates in the 30–90-day maturity band, with the effect extending to 180 days, consistent with institutional positioning horizons. The effect extends to deeper OTM strikes (10-delta), suggesting tail-risk information
rather than near-the-money noise. Short-maturity (7-day) and very long-dated
(365-day) options are insignificant, reflecting noise and illiquidity, respectively.

*The relationship is symmetric and linear.* Decomposing RR into bullish
(RR<sup>+</sup> = max(RR, 0)) and bearish (RR<sup>−</sup> = max(−RR, 0)) components shows both
are significant at the 1% level, with similar magnitudes (ratio 1.2:1). Quadratic
terms are insignificant, and state-dependency tests using rolling percentile classifications reveal no interaction between RR levels and distributional regimes.
Predictability persists across normal, tail and extreme conditions.

$$
\left(\mathrm{RR}^{+}=\max(\mathrm{RR},0)\right)
$$

$$
\mathrm{RR}^{-}=\max(-\mathrm{RR},0)
$$

*The signal persists without reversal.* Forward return blocks show the predictive effect concentrated in the first day, with cumulative regressions significant
at all horizons through day six and no sign reversal. This persistence pattern is
more consistent with information content than with transient hedging or inventory effects [6].

*Predictability attenuates after January 2024.* In the pre-2024 subsample

---

(2021–2023), both RR (*t* = 3.18) and BF (*t* = 3.44) are significant, with *R²*
= 4.58%. In the post-2024 subsample (2024–2025), RR remains significant at
5% (*t* = 2.22) but BF becomes insignificant (*t* = 0.38), with *R²* declining to
2.80%. A Chow test provides evidence of a structural break (*F* = 1.76, *p* =
0.040). Around the start of 2024, several significant developments coincided
with changes in the structure of the crypto market: the approval of spot Bitcoin
ETFs by US regulators, a sustained Bitcoin bull market, and regulatory changes
associated with broader institutional acceptance of Bitcoin as an investible asset class. These structural developments coincided with a deterioration of the
volatility smile predictive signals, a pattern consistent with the adaptive markets
hypothesis [7].

$$
R^{2}
$$

$$
R^{2}
$$

$$
(F=1.76,p=
$$

*The signal survives out-of-sample (OOS) testing.* The univariate RR model
achieves a positive OOS *R²* of 0.093% in an expanding-window pseudo OOS
exercise, outperforming the historical mean in 25 of 45 months (56%). This
result is consistent with Welch and Goyal [8] and Campbell and Thompson [9]:
simple predictors retain OOS performance, whereas multivariate models tend to
overfit.

$$
R^{2}
$$

### 1.1 Contributions to the Literature

This dissertation makes two contributions.

The primary contribution is the first documentation that Bitcoin options RR
and BF spreads predict future Bitcoin returns. Options-implied predictability
is well established in equities [2-4], and the RR spread is a standard tool in
FX [5,10]. However, no prior study has tested whether this channel operates
in cryptocurrency options. We show that it does, with significance and magnitude comparable to equity markets, extending the literature to a new asset class.
BF is also a significant predictor of returns in both the univariate and multivariate settings. The RR *t*-statistic increases from 1.91 (univariate) to 2.51 (with

---

BF) to 3.73 (full baseline) as controls are added. Robustness tests across 14
delta–tenor specifications and multiple forward-return sampling times reduce
the concern that the result is driven by specification search or parameter optimisation. Additional diagnostic tests characterise the predictive relationship
further: asymmetric decomposition indicates linearity, with quadratic terms insignificant; signal persistence tests suggest that the predictive content is consistent with information rather than transient liquidity or hedging effects; interaction and state-dependency tests indicate that the signal is present across
all market conditions tested; and an expanding-window out-of-sample exercise
provides evidence of generalisation beyond the estimation sample [8].

Second, the predictive signal attenuates after January 2024. In the pre-2024
subsample, both RR and BF are significant; in the post-2024 subsample, the RR
signal weakens and the BF signal becomes insignificant. A Chow test provides
evidence of a structural break (*F* = 1.76, *p* = 0.040). Around the start of 2024,
several significant developments coincided with changes in the structure of the
crypto market: the approval of spot Bitcoin ETFs by US regulators, a sustained
Bitcoin bull market, and regulatory changes associated with broader institutional
acceptance of Bitcoin as an investible asset class. These structural developments
coincided with a deterioration of the volatility smile predictive signals, a pattern
consistent with the adaptive markets hypothesis [7].

$$
F=1.76
$$

### 1.2 Organisation

Chapter *2* reviews the literature on options-implied information, RR spreads,
cryptocurrency market microstructure and return predictability. Chapter *3* outlines the data, variable construction and econometric methodology. Chapter *4*
presents the empirical results. Chapter *5* interprets the findings and discusses
limitations. Chapter *6* concludes.

---

## Chapter 2

## Literature Review

We examine four strands of literature that motivate the research question. Section *2.1* covers options-implied information and predictability. Section *2.2* examines RR spreads as a predictor and their application in FX and equity markets.
Section *2.3* addresses cryptocurrency derivatives and the effects of market structure on trading volume and price formation in Bitcoin derivatives. Section *2.4*
considers the relationship between market efficiency and return predictability.
Together, these strands motivate the empirical design described in Chapter *3.*

### 2.1 Options-Implied Information and Return Pre- dictability

Black [11] argued that informed traders prefer options due to leverage and limited downside, implying that option volume and prices should move ahead of
the underlying. Easley, O’Hara and Srinivas [1] developed a sequential-trade
model in which informed and uninformed traders choose between stock and
option markets. They showed that signed option volume, particularly put volume, predicts future stock returns even after controls, with effects persisting for
several days.

Pan and Poteshman [2] further tested this theory using Chicago Board Op- tions Exchange (CBOE) data, finding that put–call ratios from opening trades
predict weekly returns, whereas closing trades do not. They concluded that
opening trades by informed traders convey information.

Bali and Hovakimian [12] and related studies have shown that option prices,
rather than volume alone, also predict returns. Stocks with relatively high positive call skew (call IV > put IV) earn higher future returns. Xing, Zhang and
Zhao [3] examined the opposite case, finding that stocks with lower negative put
skew (put IV > call IV) earn lower future returns. These findings indicate that
option volatility smiles embed information about underlying prices.

Cremers and Weinbaum [4] extended Pan and Poteshman [2] by showing
that stocks with higher call-implied prices than put-implied prices (via put–call
parity) outperform. They also found that option volume positively moderates
this outperformance. Using model-free risk-neutral skewness derived from option prices, Conrad, Dittmar and Ghysels [13] showed that stocks with more
negative skewness earn higher future returns, attributing this contrarian result to
a skewness risk premium rather than informed trading. An et al. [14] similarly
found that call–put IV differentials predict cross-sectional returns after controlling for volume and other factors.

From this literature, we identify three key effects:

• Options convey information from informed trading;

• Information is reflected in both volume and price-based predictors; and

• Differences between implied call and put volatility contain significant predictive content.

---

### 2.2 RR Spreads as a Predictor in FX and Equity Markets

We define the RR spread as the difference in implied volatility between an OTM
call and an OTM put with the same absolute delta (typically 25-delta). A positive RR indicates that calls are more expensive than puts at that delta level,
implying that the market prices upside risk more richly than downside risk.
Malz [15] noted that 25-delta RRs, together with 25-delta butterflies and ATM
volatility, are standard quoting instruments for volatility smiles in FX markets.
Galati and Melick [16] also documented the Bank for International Settlements
(BIS)’s use of 25-delta FX options to gauge exchange-rate expectations. Both
the CBOE (VIX) and Deribit (DVOL) employ 50- and 25-delta options to construct their benchmark volatility indices. These studies motivate our choice of
RR configuration for the main predictor variable.

Carr and Wu [5] linked RR spreads to the variance risk premium, defined
as the gap between risk-neutral and realised variance. RR captures the skewness component of this premium, while BFs capture the symmetric component.
When the variance risk premium exhibits a longer left tail, RR is typically negative, as OTM puts become relatively more expensive. Carr and Wu showed that
the variance risk premium across several currencies is predominantly negative
and non-stationary over time and that RR captures directional asymmetries not
reflected in BF.

We define BF as the average implied volatility of an OTM call and OTM
put minus the implied volatility of an ATM option. BF therefore measures the
relative expensiveness of the wings of the volatility smile. An elevated BF indicates heightened jump risk in either direction of the underlying. Carr and Wu’s
decomposition of the volatility smile into RR and BF suggests that BF captures
symmetric volatility variation distinct from the directional information in RR.
Both components may therefore have independent predictive power for returns.

---

We test this empirically.

Jurek [10] applied this framework to S&P 500 index options, showing that a
deep OTM put-based crash risk measure predicts cross-sectional tail risk. This
reinforces the view that OTM option pricing contains meaningful information
about underlying price dynamics. As noted in Xing, Zhang and Zhao [3] (smirk
measure), Cremers and Weinbaum [4] (put–call parity) and An et al. [14] (IV
spread), related predictors are closely linked to RR, supporting its use as the
primary predictor in cryptocurrency markets.

### 2.3 Cryptocurrency Derivatives and Market Struc- ture

The defining difference between crypto derivatives and equity/FX derivatives
lies in the concentration of trading across exchanges. Deribit has accounted for
over 90% of global Bitcoin options trading volume and open interest (OI) since
2020 [17]. Binance similarly dominates the perpetual futures market, with over
40% of global trading volume and OI. By contrast, equity options trade across
multiple exchanges (such as CBOE, International Securities Exchange (ISE) and
Philadelphia Stock Exchange (PHLX)), while FX options are dispersed across
a wide range of inter-dealer OTC platforms.

We focus on Bitcoin options as they have the longest trading history among
cryptocurrencies and represent the most liquid options market in the asset class.
In practice, Bitcoin options constitute a single-venue market (Deribit), which
simplifies data collection and aggregation. This setting also allows us to abstract
from exchange-specific effects such as trading restrictions, margin policies and
regulatory domicile.

Makarov and Schoar [18] showed that substantial spot price differences
across Bitcoin exchanges persist and converge slowly, attributing these arbitrage opportunities to capital controls, regulatory fragmentation and the absence of institutional arbitrageurs. The implication for crypto options is direct: if information diffuses slowly in spot markets, option-derived signals may predict
underlying returns over longer horizons than in well-arbitraged equity and FX
markets.

Alexander, Heck and Park [19] found that Bitcoin Mercantile Exchange (Bit-
MEX) derivatives lead price discovery and are informationally efficient, particularly during volatile periods. If informed traders are active in perpetual futures,
the higher leverage and broader strategy space in options should attract similar
participation. Augustin et al. [17] examined the Bitcoin options volatility surface on Deribit, documenting a persistent volatility smile, negative skew and
a large negative variance risk premium, consistent with informed positioning
through options.

Perpetual futures have no direct analogue in traditional finance. These are
futures contracts without expiry, anchored to spot prices via a funding mechanism. When perpetual futures trade above spot, long holders pay shorts based
on the ‘perp funding rate’, and the direction reverses when they trade below
spot. The funding rate therefore correlates positively with aggregate long positioning. Empirically, it is mean-reverting and correlated with realised volatility.
We include the perpetual funding rate as a key control variable in the regression
analysis.

In January 2024, the Securities and Exchange Commission (SEC) approved
11 spot Bitcoin ETFs (e.g. BlackRock and Fidelity). ETF net inflows exceeded
USD 10 billion within the first few months, according to industry estimates.¹
Beyond introducing substantial institutional capital, ETFs facilitate arbitrage
through creation and redemption mechanisms, incentivising greater participation by institutional traders. The ETF approval coincided with a sustained Bitcoin bull market and other regulatory developments associated with broader institutional acceptance of Bitcoin as an investible asset class. These develop-

¹See, e.g., Bloomberg ETF flow data and CoinShares Digital Asset Fund Flows reports (Q1
2024).

---

ments collectively represent a significant shift in Bitcoin market structure. We
use January 2024 as a regime boundary and test for changes in predictability
across the pre-2024 and post-2024 periods.

### 2.4 Market Efficiency and Return Predictability

Under the semi-strong form of the efficient market hypothesis (EMH; Fama
[20]), publicly observable options should not predict future returns. Welch and
Goyal [8] tested a wide range of equity premium predictors (dividend yield,
earnings yield, term spread, default spread, etc.) and found no evidence of OOS
predictability. None of the predictors outperform the historical mean.

Campbell and Thompson [9] showed that imposing simple constraints on
regression models, such as restricting predicted premia to positive values, improves OOS *R².* They also found that model simplicity is positively associated with predictive accuracy. While unrestricted multivariate models tend to
overfit, restricted univariate models avoid this issue and achieve stronger OOS
performance. Following this approach, we measure OOS *R²* using a simplified
univariate version of the baseline model to test the hypothesis while mitigating
overfitting.

$$
R^{2}
$$

$$
R^{2}
$$

Predictability may also be regime-dependent. Henkel, Martin and Nardari
[21] showed that standard equity predictors, such as dividend yield and term
spread, are significant during market contractions but not expansions. Fullsample regressions that span multiple regimes may therefore obscure regimespecific effects. We test this possibility by using January 2024 as a regime
boundary.

Lo [7] extended the EMH by framing market efficiency as an evolutionary
process rather than a fixed condition. In early-stage markets with less sophisticated participants and underdeveloped infrastructure, predictable patterns may
persist; as markets mature, such patterns dissipate through arbitrage and in- creased efficiency. The decline in Bitcoin options predictability after January
2024 is consistent with this framework.

Hong and Stein [6] provided a mechanism for this process: momentum
traders amplify price movements initiated by fundamental traders as information
diffuses gradually in less efficient markets. Consistent with this framework, we
test for cumulative multi-period returns beyond the primary prediction horizon
to capture such diffusion effects.

---

## Chapter 3

## Data and Methodology

### 3.1 Data Sources

We draw on two data sources, both accessed via the Laevitas analytics application programming interface (API): the Bitcoin options-implied volatility surface
on Deribit and Deribit perpetual futures market data. Deribit is a cryptocurrency
derivatives exchange registered in Panama and has accounted for over 90% of
global Bitcoin options OI and trading volume since 2020 [17]. This concentration makes it the natural venue for analysing the Bitcoin implied volatility
surface at institutional scale. Unlike equity options, which are distributed across
multiple venues with centralised clearing (CBOE, ISE, PHLX, etc.), Bitcoin options operate effectively on a single exchange. This setting removes the need to
aggregate fragmented liquidity and avoids cross-venue synchronisation issues
that complicate equity options research.

The dataset has two components. First, the options-implied volatility surface, reported by Laevitas as interpolated implied volatilities at standardised
deltas (10, 15, 20, 25, 30, 35, 40, 45 and 50) and tenors (7, 14, 30, 60, 90,
180 and 365 days). From this surface, we extract RR and BFs for each delta–
tenor combination. Second, we use perpetual futures market data from the same
exchange, including price, 8-h funding rate, trading volume and total OI. The perpetual futures price serves as the reference price for return computation.

The sample spans April 2021–December 2025 and comprises 1,723 daily
observations (Table 3.1). April 2021 is the earliest point at which Deribit Bitcoin
options exhibit sufficient liquidity across the full delta–tenor range required for
analysis. Prior to mid-2021, 10-delta and long-tenor (180-day, 365-day) options
were thinly traded or absent from the Laevitas surface, rendering reliable RR
construction infeasible.

### 3.2 Sample

**Table 3.1:** Sample Composition by Year

| Year | Observations | Months |
| --- | --- | --- |
| 2021 (Apr–Dec) | 271 | 9 |
| 2022 | 363 | 12 |
| 2023 | 364 | 12 |
| 2024 | 366 | 12 |
| 2025 | 359 | 12 |
| Total | 1,723 | 57 |

Daily observations at 03:00 UTC from Deribit via Laevitas API. The sample spans
April 2021 through December 2025 (57 months). Options data include implied
volatility, risk-reversal spreads, and butterfly spreads; perpetual futures data include
price, funding rate, volume, and open interest. Pre-2024 subsample: 2021–2023 (998
obs). Post-2024 subsample: 2024–2025 (725 obs).

The sample divides into two regimes at January 2024. The pre-2024 subsample (April 2021–December 2023; 998 observations) captures a market dominated by crypto-native participants (i.e. proprietary trading firms, market makers and retail traders) with limited institutional oversight and no US-approved
spot Bitcoin ETF. The post-2024 subsample (January 2024 to December 2025;
725 observations) covers a period of significant market structure change: the
SEC approved 11 spot Bitcoin ETFs in January 2024, cumulative net inflows exceeded an estimated USD 10 billion within months, and a sustained bull market
and broader regulatory developments were associated with institutional accep- tance of Bitcoin as an investible asset class. We exploit this regime distinction
in Chapter 4 to test whether the predictive signal attenuates in the post-2024
period.

### 3.3 Variable Construction

#### 3.3.1 Dependent Variable: Daily Log Return

The dependent variable is the one-day-ahead log return of Bitcoin in percentage
points:

$$
r_{t,t+1}=\ln(P_{t+1}/P_t)\times100
$$

where P<sub>t</sub> is the Deribit perpetual futures price at 03:00 UTC on day t. Log
returns are additive over time and symmetric in proportional gains and losses.
ˆ implies a ˆ
Scaling by 100 converts to percentage points: a coefficient of *β* β
percentage-point change in expected daily return per unit change in the predictor.

$$
P_{t}
$$

$$
\hat{\beta}
$$

$$
\hat{\beta}
$$

#### 3.3.2 RR Spread

The RR spread is the implied volatility difference between an OTM call and an
OTM put at matched absolute delta and tenor:

$$
R R_{\delta,\tau}=I V_{c a l l}(\delta,\tau)-I V_{p u t}(\delta,\tau),(2)
$$

where *δ* is the option delta (absolute value) and *τ* is the tenor. A positive
RR indicates that calls are more expensive than puts in implied volatility terms
at the same delta, reflecting net demand for upside exposure over downside
protection. This is the standard quoting convention for directional skew in FX
options markets [15] and is adopted directly by Deribit.

$$
\delta
$$

$$
\tau
$$

The primary specification uses *δ* = 25 and *τ* = 90 days (25D_90D). The
25-delta choice follows FX convention. Near-the-money options (50-delta) are
symmetric in price sensitivity and contain limited directional information, while
extreme-delta options (5-delta, 10-delta) are illiquid and noisy. The 25-delta

$$
\delta=25
$$

$$
\tau=90
$$ strike therefore balances informational content and noise [16]. The 90-day tenor
aligns with institutional positioning horizons, as most strategies operate over
one-to-three-month maturities, while maintaining sufficient liquidity. It also coincides with peak OI on the Deribit term structure, where activity concentrates
around quarterly expiries.

We also examine the 10-delta specification (10D_90D) as a robustness check.
If the RR signal persists at 10-delta, it supports a tail-risk interpretation, indicating that predictive information resides in the extreme wings of the distribution
rather than near-the-money options.

#### 3.3.3 BF

BF is defined as

$$
B F_{\delta,\tau}=\frac{1}{2}\left(I V_{c a l l}(\delta,\tau)+I V_{p u t}(\delta,\tau)\right)-I V_{A T M}(\tau),(3)
$$

where *IVATM* is the at-the-money implied volatility at tenor *τ.* BF measures
the average OTM premium relative to ATM (the ‘wings’ of the volatility smile)
without regard to direction. A high BF indicates that both tails are expensive,
reflecting elevated jump risk in either direction.

$$
IV_{ATM}
$$

BF is a significant predictor of returns in its own right (*t* = 2.13 in a univariate
regression, significant at 5%). In the full baseline, BF remains significant (*t* =
2.34). We report both RR and BF results in Chapter *4.*

#### 3.3.4 Control Variables

The baseline model includes eleven control variables (including five lagged
daily returns), each capturing a dimension of the information environment that
may confound the RR–return relationship. These are described below.

**Realised volatility (RV)** is the rolling standard deviation of daily log returns over a 36-day trailing window. This serves as the empirical counterpart
to instantaneous volatility, which influences both implied volatility levels (and
hence RR and BF) and return magnitudes. Including *RV* helps ensure that the predictive power attributed to RR does not reflect a volatility proxy. The 36-
day window provides a smooth estimate while remaining responsive to regime
changes.

**Perpetual funding rate** *(Funding)* is an hourly snapshot of Deribit’s instantaneous 8-hour equivalent funding rate, scaled to a daily rate by multiplying by
three. Unlike exchanges that fix a funding rate at discrete 8-hour intervals (e.g.
Binance), Deribit computes the funding rate continuously from the live premium
of the perpetual mark price over the spot index: (Mark−Index)/Index. The rate
is expressed as an 8-hour equivalent for convention. Laevitas records this live
rate at hourly intervals; the value at our 03:00 UTC observation is the instantaneous rate at that moment. The funding rate captures aggregate directional
positioning in the perpetual futures market: when longs dominate (positive basis), longs pay shorts, and vice versa. It controls for directional sentiment and
risk appetite in the perpetual futures market.

Lagged RR (RR<sub>t−1</sub>, RR<sub>t−2</sub>) represents one- and two-day lagged values of
RR. Given the high persistence of RR (daily autocorrelation 0.978), the contemporaneous level may proxy for lagged predictability. Including two lags
controls for this autocorrelation and helps ensure that the RR coefficient captures the incremental information in current RR beyond what was observable in
prior periods.

$$
(RR_{t-1},RR_{t-2})
$$

**Implied daily volume** *(Volume)* is the 24-hour cumulative trading volume at
time *t,* measured in USD billions. Volume controls for trading intensity, which
may influence both the options surface and subsequent returns.

**Open interest (OI)** reflects the total OI on Deribit perpetual futures, measured in USD billions as a snapshot at 03:00 UTC. Rising *OI* indicates new
positions being opened, while falling *OI* reflects unwinding. Although *OI* is
statistically insignificant across specifications, it is retained to rule out the possibility that the RR signal reflects aggregate positioning levels.

Lagged returns (r<sub>t−k,t−k+1</sub>, k = 1,...,5) are the five previous daily log

$$
(r_{t-k,t-k+1},k=1,\ldots,5)
$$ returns, included to control for return autocorrelation at multiple horizons. Including five lags is standard in return predictability regressions to ensure that
serial dependence in the return series is fully absorbed. Only the first lag is individually significant (*t* = −2.38); lags two through five are insignificant across
all configurations (Appendix A.2). The RR coefficient is stable across all lag
specifications, indicating that the signal is not an artefact of return autocorrelation.

### 3.4 Observation Timing

All variables are observed daily at 03:00 UTC, and the dependent variable is
the return over the subsequent 24 h (03:00 UTC day *t* to 03:00 UTC day *t* + 1).
Three considerations motivate this timing.

First, 03:00 UTC falls after Deribit’s end-of-day reset, avoiding rebalancing
noise around the daily settlement. The options surface at this point therefore
reflects settled positioning rather than transient end-of-day flows.

Second, the Deribit daily settlement occurs at 08:00 UTC, within the forward
return window. Funding accrues continuously throughout this window, and the
instantaneous rate observed at 03:00 UTC reflects market conditions at the start
of the prediction period.

Third, this timing is chosen on economic, rather than statistical, grounds. As
a robustness check, Chapter *4* reports results for all 24 possible starting hours.
The signal is not an artefact of the observation time. The 25D_90D specification
yields significant results (*p* < 0.05) across most starting hours, with the strongest
effects clustered in the late US/early Asian session (00:00–06:00 UTC), consistent with the institutional positioning interpretation.

### 3.5 Econometric Framework

The baseline predictive regression takes the form,

---

$$
\begin{aligned}&r_{t,t+1}=\alpha+\beta_{1}RR_{t}+\beta_{2}BF_{t}+\beta_{3}RV_{t}+\beta_{4}Funding_{t}+\beta_{5}RR_{t-1}+\beta_{6}RR_{t-2}\\&+\sum_{k=1}^{5}\beta_{6+k}r_{t-k,t-k+1}+\beta_{12}Volume_{t}+\beta_{13}OI_{t}+\varepsilon_{t},(4)\\ \end{aligned}
$$

where r<sub>t,t+1</sub> is the daily log return in percentage points (×100). All variables
are observed at 03:00 UTC, and the model predicts the subsequent daily return.
Specifications are as follows:

$$
r_{t,t+1}
$$

• *RR:* Risk-reversal spread (25∆, 90-day);

• *BF:* Butterfly spread (25∆, 90-day);

• *RV:* Realised volatility (rolling std of log returns, 36-day window);

• *Funding:* Perpetual funding rate scaled to daily rate;

• RR<sub>t−1</sub>, RR<sub>t−2</sub>: Lagged RR at t − 1 and t − 2 days (persistence controls);

$$
RR_{t-1},RR_{t-2};
$$

• r<sub>t−k,t−k+1</sub>
tion controls);

(*k* = *1,...,5):* Five lagged daily returns (return autocorrela-

$$
r_{t-k,t-k+1}\left(k=1,\ldots,5\right)
$$

• *Volume:* Implied daily volume in USD bn (24-hour notional);

• *OI:* Total OI in USD bn (snapshot at t).

$$
\begin{aligned}&\textit{OI:}\\ \end{aligned}
$$

The dependent variable is r<sub>t,t+1</sub> = ln(P<sub>t+1</sub>/P<sub>t</sub>) × 100, expressed in percentage points. *N* = 1,686 after *RV* warm-up (36 daily observations). The model
has thirteen regressors (fourteen parameters including the intercept). Standard
errors are heteroskedasticity and autocorrelation consistent (HAC; Newey and
West [22]) with five lags. The baseline specification includes no quadratics,
interactions, or mean-centring. Five lagged daily returns control for return autocorrelation at multiple horizons, helping ensure that the RR signal is not an
artefact of serial dependence in the return series itself.

$$
r_{t,t+1}=\ln(P_{t+1}/P_t)\times100
$$

#### 3.5.1 Inference

All *t*-statistics and *p*-values use HAC standard errors via the Newey and West
[22] estimator with a fixed bandwidth of five lags. The daily return series exhibits negligible autocorrelation (AC(1) = −0.047), whereas the predictors
are highly persistent. RR and its lags display strong autocorrelation (AC(1) =
0.978), and Bitcoin residuals are heteroskedastic, with volatility varying by a
factor of five or more across the sample. HAC standard errors address both features simultaneously and provide conservative inference throughout. The fivelag bandwidth is fixed ex ante and is consistent with standard HAC practice for
daily data (Newey and West [23]).

#### 3.5.2 Model-Building Strategy

The results in Chapter *4* proceed from simple to more comprehensive specifications:

• **Univariate RR:** Tests whether RR alone predicts returns;

• **RR + BF:** Tests whether BF independently predicts returns alongside RR;
and

• **Baseline (*13* variables):** Adds all controls, including five lagged returns,
to assess whether the RR signal survives.

This progression clarifies the source of predictive power. A coefficient that remains significant after adding controls is less consistent with a simple omittedvariable explanation. The *t*-statistic on RR increases from 1.91 (univariate) to
2.51 (with BF) to 3.73 (full baseline), indicating that both RR and BF contribute
independently to the predictive model.

#### 3.5.3 Robustness Framework

Beyond the baseline, we conduct three robustness tests to provide evidence that
the main result is not driven by specification search, parameter optimisation or
cherry-picking of regime boundaries.

---

**Full specification grid (14 specifications).** Rather than reporting only the
primary specification, Chapter *4* presents results across all 14 delta–tenor combinations (deltas of 10 and 25 crossed with tenors of 7–365 days). This addresses concerns regarding specification selection. Significance clusters in the
30–90-day tenor band, with the effect extending to 180 days, at both delta levels,
consistent with institutional positioning horizons.

**Forward-return sampling time.** We re-estimate the baseline regression
using forward returns computed at each hour of the day (00:00–23:00 UTC)
rather than only the primary 03:00 UTC sampling time. This tests whether the
result is sensitive to the choice of observation window and whether predictability
is an artefact of a particular sampling convention.

**Regime boundary sensitivity.** We divide the sample into pre-2024 (2021–
2023) and post-2024 (2024–2025) subsamples and estimate the baseline regression separately. A Chow structural break test evaluates whether coefficients
differ across regimes. In addition, we vary the regime boundary by ±90 days
around January 2024 to verify that the attenuation result is not driven by the
specific choice of cutoff date.

#### 3.5.4 Other Diagnostic Tests

We supplement the robustness tests with four diagnostic exercises that characterise different aspects of the predictive relationship.

Asymmetric decomposition. We decompose RR into positive (RR<sup>+</sup>) and
negative (RR<sup>−</sup>) components to assess whether predictability is symmetric across
bullish and bearish sentiment or concentrated in one direction. Quadratic terms
are also tested. Symmetry with insignificant quadratics would indicate linearity
of the regression relationship.

$$
(RR^{+})
$$

$$
(R R^{-})
$$

**Signal persistence.** Forward-return block regressions test whether the RR
signal persists or reverses over subsequent days. Persistence without reversal
is more consistent with information content than with temporary price pressure or liquidity effects. We supplement the block decomposition with cumulative
return regressions over one to six forward days.

**Interaction and state-dependency tests.** We interact moderating variables
(DVOL, RR bid–ask spread, OI and RV) with RR individually to test whether
predictability varies with market conditions. Interactions are orthogonalised via
the Frisch-Waugh-Lovell theorem to mitigate multicollinearity with main effects. State-dependency dummies based on rolling percentile classifications further test the pervasiveness of the signal across all market states.

**Out-of-sample validation.** An expanding-window pseudo OOS test, following Campbell and Thompson [9], estimates the model using data up to day
t and predicts r<sub>t,t+1</sub>. The minimum training window is 12 months. The OOS
2
*R²* is *ROOS* = 1 *− SSEOOS/SSTOOS,* benchmarked against the expanding historical mean return. This tests generalisation beyond the estimation sample and
directly addresses the Welch and Goyal [8] finding that in-sample predictability
often fails out of sample.

$$
r_{t,t+1}
$$

$$
R_{OOS}^{2}=1-SSE_{OOS}/SST_{OOS}
$$

$$
R^{2}
$$

### 3.6 Specification Diagnostics

Three diagnostic checks accompany the baseline regression.

**Variance inflation factors (VIF).** We assess multicollinearity using VIF for
each regressor. RR and its lags (RR<sub>t−1</sub>, RR<sub>t−2</sub>) exhibit elevated VIFs (range
26–47) by construction, as they represent the same variable at adjacent time
points with autocorrelation of 0.978. Elevated VIF inflates standard errors, rendering tests more conservative, but does not bias coefficient estimates. All other
regressors have VIF values below five. The high VIF among the RR variables
is therefore not problematic, as the lags are included to absorb persistence and
isolate the incremental contribution of *RR.*

$$
(RR_{t-1},RR_{t-2})
$$

**Durbin–Watson statistic.** We assess residual autocorrelation using the Durbin–
Watson (DW) test. The DW statistic in the baseline regression is close to 2.0, indicating negligible first-order autocorrelation. Together with HAC standard
errors, this indicates that inference is not materially distorted by residual serial
dependence.

**Observations-to-variable ratio.** With *N* = 1,686 regression-ready observations (after realised volatility (RV) warm-up and lag construction) and thirteen regressors, the observations-to-regressor ratio is approximately 130:1, well
above conventional thresholds for stable OLS estimation. In the smaller post-
2024 subsample (*N* = 724 after warm-up), the ratio remains above 52:1.

---

## Chapter 4

## Results

We estimate the baseline predictive regression (Eq. (4)) using daily observations
at 03:00 UTC. This chapter presents the empirical results, beginning with descriptive statistics and progressing through the main regression, robustness tests
and OOS validation.

### 4.1 Descriptive Statistics

**Table 4.1:** Descriptive Statistics: Baseline Variables (25D_90D)

| Variable | N | Mean | Std | Skew | Kurt | AC(1) |
| --- | --- | --- | --- | --- | --- | --- |
| RR | 1,723 | -0.195 | 5.034 | -0.93 | 0.83 | 0.978 |
| BF | 1,723 | 1.766 | 0.781 | 0.56 | 0.16 | 0.925 |
| RV (36-day) | 1,687 | 0.028 | 0.010 | 0.89 | 1.08 | 0.991 |
| Funding (daily) | 1,723 | 0.013 | 0.045 | -2.45 | 46.68 | 0.607 |
| Volume (USD bn) | 1,723 | 1.347 | 1.504 | 2.38 | 6.67 | 0.744 |
| OI (USD bn) | 1,723 | 15.48 | 12.00 | 1.30 | 0.61 | 0.994 |
| Return (%) | 1,722 | 0.023 | 2.965 | -0.36 | 4.83 | -0.047 |

This table reports summary statistics for the baseline variables. Daily observations at
03:00 UTC from April 2021 through December 2025 (25D_90D specification). Return
is the daily log return scaled to percentage points (×100); mean return of 0.023%
corresponds to approximately 8.4% annualised. Volume is the 24-hour notional trading
volume in USD billions (levels). AC(1) is the first-order autocorrelation coefficient.

Table 4.1 reports summary statistics for the baseline variables. Daily observations are made at 03:00 UTC from April 2021 through December 2025
(25D_90D specification). *Return* is the daily log return scaled to percentage points (×100); mean return of 0.023% corresponds to approximately 8.4% annualised. Volume is the 24-hour notional trading volume in USD billions (levels). AC(1) is the first-order autocorrelation coefficient. The following observations are made:

• RR has extreme persistence (AC(1) = 0.978), motivating lagged *RR* controls;

• Funding rate has heavy tails (kurtosis = 46.68), driven by liquidation cascades;

• Daily return has near-zero autocorrelation (−0.047), consistent with weakform efficiency; and

• Daily returns range from −24.5% to 12.8%, with a standard deviation of
2.97%.

### 4.2 Correlation Matrix

**Table 4.2:** Pairwise Correlations: Baseline Variables

|  | RR | BF | RV | Fund | Vol | OI | Ret |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RR | 1.000 |  |  |  |  |  |  |
| BF | -0.257 | 1.000 |  |  |  |  |  |
| RV | -0.361 | 0.363 | 1.000 |  |  |  |  |
| Fund | 0.404 | -0.117 | -0.171 | 1.000 |  |  |  |
| Vol | 0.104 | -0.412 | -0.303 | 0.083 | 1.000 |  |  |
| OI | 0.202 | -0.548 | -0.426 | 0.117 | 0.772 | 1.000 |  |
| Ret | 0.050 | 0.049 | -0.023 | -0.047 | -0.019 | -0.015 | 1.000 |

Pairwise Pearson correlations for the baseline variables. Daily observations at 03:00
UTC (25D_90D specification, N = 1,687). RR<sub>t−1</sub> and RR<sub>t−2</sub> omitted from the
matrix: ρ(RR,RR<sub>t−1</sub>) = 0.978, ρ(RR,RR<sub>t−2</sub>) = 0.957.

$$
N=1{,}687)
$$

$$
\mathsf{RR}_{t-1}
$$

$$
\mathrm{RR}_{t-2}
$$

$$
\rho(\mathbf{RR},\mathbf{RR}_{t-1})=0.978,\rho(\mathbf{RR},\mathbf{RR}_{t-2})=0.957
$$

Pairwise Pearson correlations for the baseline variables are shown in Table 4.2. Daily observations are made at 03:00 UTC (25D_90D specification,
N = 1,687). RR<sub>t−1</sub> and RR<sub>t−2</sub> are omitted from the matrix: ρ(RR<sub>t</sub>,RR<sub>t−1</sub>) =
0.978, ρ(RR<sub>t</sub>,RR<sub>t−2</sub>) = 0.957. We make the following observations:

$$
N=1,687).RR_{t-1}
$$

$$
RR_{t-2}
$$

$$
\rho(RR_{t},RR_{t-1})=
0.978,\rho(RR_{t},RR_{t-2})=0.957
$$

---

• RR–BF correlation is −0.26: moderate negative, indicating that they capture distinct information;

• *RR*–*Ret* correlation is 0.050: small positive, consistent with weak-butpersistent predictability;

• *Volume*–*OI* correlation is 0.77: the strongest pairwise relationship, reflecting joint scaling with market size; and

• *BF*–*OI* correlation is −0.55: the second strongest pairwise relationship.

### 4.3 Main Regression Results

Table 4.3 reports OLS coefficient estimates from predictive regressions of daily
Bitcoin log returns (in percentage points) on *RR* spread and control variables.
Column (1) includes *RR* only, Column (2) includes *BF* only and Column (3)
includes both *RR* and *BF.* Column (4) presents the full baseline model with
thirteen regressors: *RR, BF, RV* (36-day rolling window), perpetual funding
rate (daily), lagged RR at t − 1 and t − 2, five lagged daily returns r<sub>t−1</sub> through
r<sub>t−5</sub>, implied daily trading volume and OI.

$$
r_{t-1}
$$

$$
r_{t-5}
$$

*N* declines from 1,722 in Columns (1)–(3) to 1,686 in Column (4) due to
the RV warm-up period (36 daily observations) and lag construction. Volume
is measured in USD billions (24-hour notional in levels), and OI is measured in
USD billions (snapshot). *t*-statistics, based on Newey and West [22] standard
errors with five lags, are reported in parentheses. ***, ** and * denote statistical significance at the 1%, 5% and 10% levels, respectively. The following
observations are made:

• **Column (1):** RR is marginally significant (*t* = 1.91). Positive coefficient:
higher RR (bullish skew) predicts positive daily returns;

ˆ
• **Column (2):** BF is independently significant at 5% (*t* = 2.13, *β* =
0.186);

$$
\hat{\beta}=
$$

---

• **Column (3):** Both RR (*t* = 2.51) and BF (*t* = 2.90) are significant in the
joint model;

• **Column (4):** RR remains significant in the full 13-variable baseline (*t* =
3.73). The coefficient increases from 0.030 (univariate) to 0.385; this
increase and its interpretation are discussed in Section 4.3.1 below. *R²*
increases from 0.66% to 3.01%;

$$
R^{2}
$$

• The first lagged return r<sub>t−1</sub> is significant at 5% (t = −2.38) with a negative coefficient; lags two through five are individually insignificant. The
RR signal is not an artefact of return autocorrelation;

$$
r_{t-1}
$$

• RR<sub>t−1</sub> is significant at 5% (t = −2.23), indicating mild reversal in the
first lag after controlling for all other variables; and

$$
\mathrm{RR}_{t-1}
$$

• RR<sub>t−2</sub> is insignificant (t = −0.27). The second lag is not reliably distinct
from zero once other controls are included.

$$
\mathrm{RR}_{t-2}
$$

#### 4.3.1 Coefficient Interpretation: RR Innovation

The RR coefficient increases from 0.030 in the univariate regression (Column (1))
to 0.385 in the full baseline (Column (4)). This section traces the source of this
increase and establishes its interpretation.

Table 4.4 adds regressors incrementally to the predictive regression and reports the RR coefficient at each stage.

The coefficient is stable at approximately 0.03–0.06 through the first four
stages. The step change occurs at Stage (5), when lagged RR enters the model.
RR is highly persistent (AC(1) = 0.978), so most of the variation in the RR level
reflects information already present in the previous period. Including lagged RR
ˆ
as controls partials out this persistent component, so β<sub>RR</sub> in the baseline isolates
the predictive content of the *RR innovation:* the part of the current-period RR
that is not explained by its own recent history.

$$
\hat{\beta}_{RR}
$$

---

The AR(2) regression of RR on its own lags explains a majority of RR variation (Appendix A.3), with the residual RR innovation (effectively the differenced RR) accounting for the rest. After controlling for the lagged RR variables,
the baseline regression achieves the same outcome for the non-differenced RR
main regressor. The baseline regression (Column (4)) therefore equivalently
tests whether this innovation, instead of the RR level, predicts returns.

ˆ ˆ
The univariate coefficient (β<sub>RR</sub> = 0.030) and the baseline coefficient (β<sub>RR</sub> =
0.385) yield comparable economic impacts when scaled by the appropriate standard deviations. A one-standard-deviation change in the RR level implies 0.030×
5.034 = 15 bps/day; a one-standard-deviation RR innovation implies 0.385 *×*
1.056 = 41 bps/day (Appendix A.3). The univariate coefficient estimate is
smaller because it aggregates the persistent RR level effect with the innovation
component, which mutes the effect of additional new information. The baseline
estimate isolates the innovation and produces a larger coefficient on a smaller
regressor.

$$
(\hat{\beta}_{RR}=0.030)
$$

$$
(\hat{\beta}_{RR}=
5.034=15
$$

$$
0.385\times
1.056\;=\;41
$$

This interpretation applies throughout the chapter. All subsequent regres-
ˆ
sions (Tables 4.5–4.12) include RR<sub>t−1</sub> and RR<sub>t−2</sub> as controls, so β<sub>RR</sub> in every
table represents the effect of the RR innovation rather than the RR level.

$$
\mathrm{RR}_{t-1}
$$

$$
\mathrm{RR}_{t-2}
$$

$$
\hat{\beta}_{RR}
$$

### 4.4 Robustness Tests: RR Specifics and Return Hori- zons

The baseline model (Eq. (4)) applies to all 14 RR specifications at the daily
ˆ
horizon. As in all subsequent tables, lagged RR is included, so the reported β<sub>RR</sub>
captures the RR innovation effect (Section 4.3.1). Table 4.5 shows specifications
that reach at least 5% significance. Full robustness across all 14 specifications
is reported in Appendix A.4.

$$
\hat{\beta}_{RR}
$$

Table 4.5 reports the *t*-statistic on *RR* for each specification that reaches 5%
significance at the daily horizon. Bold denotes the primary specification. The baseline model (Eq. (4)) is estimated separately for each of 14 delta/maturity
combinations. Four specifications are omitted (10D_7D, 10D_365D, 25D_7D,
25D_365D): not significant at 5% at the daily horizon. The full 14-specification
grid is available in Appendix A.4. Daily observations are made at 03:00 UTC,
t-statistics are based on Newey and West [22] standard errors with 5 lags. <sup>∗∗∗</sup>, <sup>∗∗</sup>
∗
and denote statistical significance at the 1%, 5% and 10% levels, respectively.
The following observations are made:

• **10 of 14 specifications** reach 5% significance at the daily horizon. The
signal is pervasive across the delta/maturity space;

• Significance clusters in the **30D–90D maturity band,** with the effect extending to 180D, consistent with institutional positioning horizons;

• 25D_30D has the highest *t*-statistic (4.00) among all specs at the daily
horizon, closely followed by 25D_90D (*t* = 3.73);

• 10D_90D (delta robustness) is strongly significant (*t* = 3.40), indicating
the signal extends to deeper OTM strikes; and

• Short-maturity (7D) and very long-maturity (365D) are absent, likely reflecting noise at the short end and illiquidity at the long end.

**Time-of-day robustness.** The primary results use 03:00 UTC daily observations. To verify the finding does not depend on this choice, the baseline model
is estimated at all 24 possible daily starting hours:

Of the 24 starting hours, 23 produce significant results at the 5% level (min
*t* = 1.75, mean *t* = 3.24). The choice of 03:00 UTC does not drive the finding.
Figure 4.1 visualises the full distribution.

### 4.5 Asymmetry: RR + vs RR− Decomposition

4.5 Asymmetry: RR + vs RR − Decomposition

Here, we decompose RR into bullish (RR<sub>t</sub><sup>+</sup> = max(RR,0)) and bearish (RR<sub>t−</sub> =
max(−RR,0)) components to test whether the predictive signal is symmetric.

$$
(RR_{t}^{+}=\max(RR,0))
$$

$$
(RR_{t}^{-}=
\max(-RR,0))
$$

---

**Time-of-Day Robustness: RR Significance Across 24 Starting Hours**

| Daily observation hour (UTC) | Baseline t-statistic for RR | 5% significance (t = 1.96) |
| --- | --- | --- |
| 00 | 2.15 | 1.96 |
| 01 | 2.42 | 1.96 |
| 02 | 2.85 | 1.96 |
| 03 | 3.58 | 1.96 |
| 04 | 3.58 | 1.96 |
| 05 | 2.85 | 1.96 |
| 06 | 2.70 | 1.96 |
| 07 | 2.82 | 1.96 |
| 08 | 2.52 | 1.96 |
| 09 | 2.53 | 1.96 |
| 10 | 3.03 | 1.96 |
| 11 | 2.44 | 1.96 |
| 12 | 2.51 | 1.96 |
| 13 | 3.35 | 1.96 |
| 14 | 2.07 | 1.96 |
| 15 | 3.26 | 1.96 |
| 16 | 3.18 | 1.96 |
| 17 | 2.70 | 1.96 |
| 18 | 3.63 | 1.96 |
| 19 | 2.56 | 1.96 |
| 20 | 2.48 | 1.96 |
| 21 | 3.22 | 1.96 |
| 22 | 2.48 | 1.96 |
| 23 | 2.09 | 1.96 |

Figure 4.1: Baseline t<sub>RR</sub> at each of 24 daily starting hours. 23 of 24 bars exceed the
5% significance threshold (dashed line). Red = primary specification (03:00 UTC).

$$
t_{RR}
$$

This table reports OLS coefficient estimates from predictive regressions of
daily Bitcoin log returns (in percentage points) on decomposed RR components.
RR<sup>+</sup> = max(RR,0) captures bullish skew; RR<sup>−</sup> = max(−RR,0) captures
bearish skew. Column (1) is a linear decomposition; Column (2) adds quadratic
terms to test for non-linearity. Controls include RV, Funding, RR<sub>t−1</sub>, RR<sub>t−2</sub>,
r<sub>t−1</sub> through r<sub>t−5</sub>, Volume, OI. The sample consists of daily observations at
03:00 UTC from April 2021 through December 2025. *t*-statistics are based on
Newey and West [22] standard errors with 5 lags, reported in parentheses. <sup>∗∗∗</sup>, <sup>∗∗</sup>
∗
and denote statistical significance at the 1%, 5% and 10% levels, respectively.
The following observations are made:

$$
RR^{+}=\max(RR,0)
$$

$$
RR^{-}=\max(-RR,0)
$$

$$
\mathrm{RR}_{t-1},\mathrm{RR}_{t-2},
$$

$$
r_{t-1}
$$

$$
r_{t-5}
$$

• Both RR<sup>+</sup> (t = 3.86) and RR<sup>−</sup> (t = −3.34) are significant at 1%: bullish
RR predicts positive returns, bearish RR predicts negative returns;

$$
\mathrm{RR^{+}\ (t=3.86)\ and\ RR^{-}\ (t=-3.34)}
$$

• Both components are significant with similar magnitudes: |β<sub>RR</sub>+ | =
0.431 vs |β<sub>RR</sub>− | = 0.358 (ratio 1.2:1). The bullish component is modestly stronger, but the difference is not statistically distinguishable;

$$
\left|\beta_{RR^{+}}\right|=
0.431vs\left|\beta_{RR^{-}}\right|=0.358
$$

• Quadratic terms are both insignificant (*t* = −0.66 and *t* = 0.67), providing no evidence against a **linear** specification; and

• BF loses significance once RR is decomposed (*t* = 1.48), suggesting
that BF’s predictive contribution in the baseline model overlaps with the information captured by the directional RR components.

### 4.6 Persistence of RR Signal

This section tests how the *RR* signal persists over multiple days. Each row
regresses a non-overlapping daily forward return block on the baseline model,
where r<sub>t+k,t+k+1</sub> = α + β · RR<sub>t</sub> + controls + ε<sub>t</sub> and k = 0,1,2,...,5 days.

$$
r_{t+k,t+k+1}=\alpha+\beta\cdot R R_{t}+c o n t r o l s+\varepsilon_{t}
$$

Table 4.7 reports individual and cumulative RR and BF coefficients from
predictive regressions of non-overlapping forward daily returns on the baseline
model at time *t.* Each row corresponds to a separate regression where the dependent variable is the return over days *k* to *k* + 1 ahead (*k* = *0,1,...,5).*
The cumulative coefficient is the running sum of individual block coefficients.
*N ≈* 1,685 per block. The sample consists of daily observations at 03:00 UTC
(25D_90D specification). The following observations are made:

$$
(k=0,1,\ldots,5)
$$

$$
t=3.73,\quad\hat{\beta}=0.385
$$

ˆ = 0
• RR is strongly significant in the Day 0–1 block (*t* = 3.73, β.385)
and individually insignificant in all subsequent blocks except Day 4–5
(marginally at 10%). The signal is concentrated in the contemporaneous
daily prediction;

• BF shows persistent marginal significance across blocks (Day 1–2 through
Day 4–5, *t* ranging from 1.75 to 2.07), suggesting that the symmetric
volatility premium is absorbed more gradually into prices;

• The cumulative RR coefficient rises from 0.385 to 0.620 over six days
with no reversal. The cumulative BF coefficient rises from 0.258 to 1.212
over the same horizon, also without reversal; and

• The absence of sign reversal in either cumulative series is more consistent
with information content than with transient price pressure or liquiditydriven effects, which would typically produce a subsequent reversal [6].

---

### 4.7 Interactions and State-Dependency

Table 4.8, Panel A reports OLS coefficient estimates from predictive regressions
of daily Bitcoin log returns (in percentage points) on RR, a moderator variable
and their interaction, added to the baseline model. Each column is a separate regression. Moderators include Deribit implied volatility index (*DVOL),* RR bid–
ask spread (*Spread),* total open interest *(OI)* and RV. *BF* and remaining baseline
controls included but not shown. **Panel B** reports estimates from regressions
with distributional state dummies. D<sub>core</sub>: RR falls in the 30<sup>th</sup>–70<sup>th</sup> percentile
(90-day rolling window). D<sub>tail</sub>: RR falls in the 10<sup>th</sup>–30<sup>th</sup> or 70<sup>th</sup>–90<sup>th</sup> percentile.
Dextreme: RR falls below the 10<sup>th</sup> or above the 90<sup>th</sup> percentile. Models B (D<sub>core</sub>)
and C (*D*<sub>non−core</sub>) are also tested, with both interaction terms insignificant. The
sample contains *N* = 1,686 daily observations at 03:00 UTC from April 2021
through December 2025. *t*-statistics are based on Newey and West [22] standard errors with 5 lags. <sup>∗∗∗</sup>, <sup>∗∗</sup> and <sup>∗</sup> denote significance at the 1%, 5% and 10%
levels. The following observations are made:

$$
D_{core}
$$

$$
30^{th}-70^{th}
$$

$$
D_{tail};
$$

$$
10^{th}-30^{th}
$$

$$
70^{th}-90^{th}
$$

$$
D_{extreme}
$$

$$
10^{th}
$$

$$
90^{th}
$$

$$
(D_{core})
$$

$$
(D_{non-core})
$$

• **All four interactions are insignificant.** RR *×* DVOL (*t* = −1.38), RR
*×* Spread (*t* = 0.59), RR *×* OI (*t* = 0.54) and RR *×* RV (*t* = −1.38).
Implied volatility, liquidity, market depth and realised volatility show no
evidence of moderating the signal;

• The RR coefficient *remains* strongly significant across all interaction specifications (min *t* = 3.29), indicating that the RR signal is not subsumed
by any of the moderators;

• **No state-dependency effect is detected.** All dummy and interaction
terms are insignificant. The estimates do not indicate meaningful state
dependence; and

• The core RR coefficient remains significant (*t* = 3.61) regardless of which
state-dependency structure is added. The estimates suggest predictability is not confined to crisis-like states, consistent with a systematic information channel.

### 4.8 Regime Comparison: Pre-2024 vs Post-2024

Table 4.9 reports OLS coefficient estimates from the baseline model estimated
separately on pre-2024 (April 2021–December 2023) and post-2024 (January
2024–December 2025) subsamples. The dependent variable is the daily log
return in percentage points. Observations-to-variable ratios are as follows. Pre-
2024: 962/14 = 69:1, and post-2024: 724/14 = 52:1. *N* in each subsample
reflects the *RV* warm-up (36 observations lost at the start of the pre-2024 regime)
and lag construction. A Chow structural break test at January 2024 indicates that
the coefficients differ between regimes (*F* = 1.76, *p* = 0.040). *t*-statistics are
based on Newey and West [22] standard errors with 5 lags, reported in parentheses. <sup>∗∗∗</sup>, <sup>∗∗</sup> and <sup>∗</sup> denote statistical significance at the 1%, 5% and 10% levels,
respectively. The following observations are made:

• **Pre-2024:** *RR* is strongly significant (*t* = 3.18). *BF* reaches 1% significance (*t* = 3.44). *R²* = 4.58%;

$$
(t=3.44).\;R^{2}=4.58\%
$$

• **Post-2024:** *RR* remains significant at 5% (*t* = 2.22), but *BF* becomes
insignificant (*t* = 0.38). *R²* drops to 2.80%;

$$
R^{2}
$$

• The overall predictive signal attenuates after January 2024, a period of
significant market structure change (see Chapter 5);

• The first lagged return (r<sub>t−1</sub>) is significant in the post-2024 regime (t =
−2.37) but not in the pre-2024 regime (*t* = −1.63). Lags two through
five are insignificant in both regimes;

$$
(r_{t-1})
$$

• Funding rate is significant in the pre-2024 period (*t* = −2.04) but insignificant post-2024 (*t* = 0.69), consistent with a structural shift in derivatives
market microstructure.

---

A Chow structural break test formally evaluates whether the regression coefficients differ across the two regimes.

Table 4.10 indicates a structural break at the January 2024 boundary (*F* =
1.76, *p* = 0.040), suggesting that the regression coefficients differ between the
pre-2024 and post-2024 regimes.

$$
(F=
$$

To verify that the regime result is not driven by the specific choice of cutoff
date, Table 4.11 re-estimates the baseline model using five alternative regime
boundaries ranging from July 2023 to July 2024.

The pre > post *R²* decline is consistent across all five cutoff dates, suggesting that the attenuation result is not solely driven by the specific January 2024
boundary. RR is significant at 1% in the pre-2024 subsample regardless of cutoff, while post-2024 significance attenuates progressively with later boundaries
(from *t* = 2.22 at January 2024 to *t* = 0.84 at July 2024).

$$
R^{2}
$$

### 4.9 Out-of-Sample Evidence

An expanding-window pseudo OOS test evaluates whether the in-sample predictability generalises to unseen data. Following Campbell and Thompson [9],
the OOS test uses the univariate RR specification (the RR level, without lagged
RR controls); simple predictors typically retain OOS performance where multivariate models overfit. The model is estimated on data up to month *M,* then
used to predict daily returns in month *M* + 1. The minimum training window is
12 months (first prediction: April 2022).

Table 4.12 reports OOS *R²* from the expanding-window exercise. The univariate RR model achieves positive OOS *R²* (0.093%), beating the historical
mean in 25 of 45 months (56%). This provides evidence that the RR signal
carries predictive content beyond the training sample.

$$
R^{2}
$$

$$
R^{2}
$$

Table 4.13 reports cumulative OOS *R²* for the univariate RR model, split
by pre-2024 and post-2024 prediction months. OOS *R²* is benchmarked against

$$
R^{2}
$$

$$
R^{2}
$$ the expanding historical mean [9]. Daily predictions are made at 03:00 UTC
(25D_90D specification). The stronger post-2024 OOS performance does not
contradict the multivariate attenuation in Table 4.9: Table 4.13 is a univariate
OOS exercise, whereas Table 4.9 reports multivariate in-sample estimates. This
is consistent with the Campbell and Thompson [9] finding that simple models
retain OOS performance where multivariate models do not.

**Out-of-Sample Performance: Univariate RR Model (25D 90D, daily at 03:00 UTC)**

| Category | Cumulative OOS R-squared (%) |
| --- | --- |
| May 2022 | 0.62 |
| Sep 2022 | -0.18 |
| Jan 2023 | -0.24 |
| May 2023 | -0.23 |
| Sep 2023 | -0.24 |
| Jan 2024 | 0.01 |
| May 2024 | 0.21 |
| Sep 2024 | 0.16 |
| Jan 2025 | 0.26 |
| May 2025 | 0.22 |
| Sep 2025 | 0.22 |
| Jan 2026 |  |

**Figure 4.2:** Cumulative OOS *R²* over time (univariate RR model, daily frequency at
03:00 UTC). Positive cumulative *R²* indicates out-of-sample predictive content. Early
months (2022) show high variance due to small cumulative prediction samples.

$$
R^{2}
$$

$$
R^{2}
$$

### 4.10 Summary of Findings

Summary findings are reported as follows:

• **RR predicts daily Bitcoin returns.** The 25-delta, 90-day RR spread is
significant at 1% in the fully controlled model (*t* = 3.73, *R²* = 3.01%) at
the daily horizon;

$$
t=3.73,R^{2}=3.01\%
$$

• **BF also predicts returns.** BF is significant in the joint RR + BF model
(*t* = 2.90) and in the full baseline (*t* = 2.34). The RR *t*-statistic increases
from 1.91 (univariate) to 2.51 (with BF) to 3.73 (full baseline) as controls
are added;

• **The signal is robust across specifications.** At the daily horizon, 10 of 14 delta/maturity configurations reach 5% significance. The effect concentrates in the 30D–90D maturity band and extends to 180D;

• The effect is approximately symmetric and linear. Both bullish (RR<sup>+</sup>:
t = 3.86) and bearish (RR<sup>−</sup>: t = −3.34) components are significant
at 1% with similar magnitudes (|β<sub>RR</sub>+ | = 0.431 vs |β<sub>RR</sub>− | = 0.358).
Quadratic terms are insignificant. The signal is not concentrated in tail
states;

$$
(RR^{+}
$$

$$
t\;=\;3.86)
$$

$$
\langle\left|\beta_{RR^{+}}\right|=0.431vs\left|\beta_{RR^{-}}\right|=0.358\rangle
$$

ˆ
• The signal persists without reversal. Cumulative β<sub>RR</sub> trends upwards
from 0.385 (day 1) to 0.620 (day 6), with no sign reversal. This persistence pattern is more consistent with information content than with transient price pressure or hedging effects [6];

$$
\hat{\beta}_{RR}
$$

• **No interaction effects.** All four interaction terms (RR *×* DVOL, RR *×*
Spread, RR *×* OI, RR *×* RV) are insignificant. The RR signal is not
moderated by implied volatility, liquidity or market depth;

• **The signal attenuates post-2024.** Pre-2024: RR *t* = 3.18, BF *t* = 3.44,
*R²* = 4.58%. Post-2024: RR *t* = 2.22, BF *t* = 0.38, *R²* = 2.80%. A
Chow test provides evidence of a structural break (*F* = 1.76, *p* = 0.040).
Around the start of 2024, several significant developments coincided with
changes in the structure of the crypto market, and the subsequent deterioration of the volatility smile predictive signals is consistent with the
adaptive markets hypothesis;

$$
R^{2}=4.58\%
$$

$$
R^{2}=2.80\%
$$

$$
F=1.76,p=0.040
$$

• **The RR signal generalises out of sample.** The univariate model achieves
positive OOS *R²* (+0.093%), beating the historical mean in 25 of 45 prediction months (56%).

$$
R^{2}\left(+0.093\%\right)
$$

---

**Table 4.3:** Predictive Regressions of Daily Bitcoin Returns on Risk-Reversal Spread

|  | (1) | (2) | (3) | (4) |
| --- | --- | --- | --- | --- |
|  | RR only | BF only | RR + BF | Baseline |
| RR | 0.030* |  | 0.040** | 0.385*** |
|  | (1.91) |  | (2.51) | (3.73) |
| BF |  | 0.186** | 0.252*** | 0.258** |
|  |  | (2.13) | (2.90) | (2.34) |
| RV |  |  |  | -10.533 |
|  |  |  |  | (-1.13) |
| Funding |  |  |  | -5.708* |
|  |  |  |  | (-1.93) |
| RRt-1 |  |  |  | -0.314** |
|  |  |  |  | (-2.23) |
| RRt-2 |  |  |  | -0.023 |
|  |  |  |  | (-0.27) |
| rt-1 |  |  |  | -0.081** |
|  |  |  |  | (-2.38) |
| rt-2 |  |  |  | 0.031 |
|  |  |  |  | (1.05) |
| rt-3 |  |  |  | 0.009 |
|  |  |  |  | (0.33) |
| rt-4 |  |  |  | -0.011 |
|  |  |  |  | (-0.43) |
| rt-5 |  |  |  | 0.025 |
|  |  |  |  | (0.89) |
| Volume |  |  |  | 0.003 |
|  |  |  |  | (0.04) |
| OI |  |  |  | 0.001 |
|  |  |  |  | (0.08) |
| Intercept | 0.028 | -0.306 | -0.415 | -0.062 |
|  | (0.41) | (-1.93) | (-2.56) | (-0.15) |
| N | 1,722 | 1,722 | 1,722 | 1,686† |
| R2 (%) | 0.25 | 0.24 | 0.66 | 3.01 |
| Adj R2 (%) | 0.19 | 0.18 | 0.55 | 2.26 |

$$
RR+BF
$$

$$
0.040^{**}
$$

$$
\mathrm{RR}_{t-1}
$$

$$
\mathrm{RR}_{t-2}
$$

$$
r_{t-1}
$$

$$
r_{t-2}
$$

$$
r_{t-3}
$$

$$
r_{t-4}
$$

$$
r_{t-5}
$$

$$
R^{2}\left(\%\right)
$$

$$
R^{2}
$$

Dependent variable: daily Bitcoin log return (%). Column (4) is the full baseline
(Eq. (4), 13 regressors). *N* drops to 1,686 in Column (4) due to RV warm-up (36 days)
and lag construction. t-statistics (Newey–West, 5 lags) in parentheses. <sup>∗∗∗</sup>p < 0.01,
<sup>∗∗</sup>p < 0.05, <sup>∗</sup>p < 0.10.

$$
^{***}p<0.01
$$

$$
^{**}p<0.05,^{*}p<0.10.
$$

---

Table 4.4: Staged Coefficient Build-Up: β<sub>RR</sub> by Model Specification (25D_90D)

$$
\beta_{RR}
$$

| Stage | Variables added | βRR | tRR | R2 (%) | N |
| --- | --- | --- | --- | --- | --- |
| (1) | RR only | 0.030 | 1.91* | 0.25 | 1,722 |
| (2) | + BF | 0.040 | 2.51** | 0.66 | 1,722 |
| (3) | + RV | 0.038 | 2.33** | 0.73 | 1,686 |
| (4) | + Funding | 0.056 | 2.90*** | 1.29 | 1,686 |
| (5) | + RRt-1, RRt-2 | 0.321 | 3.28*** | 2.21 | 1,686 |
| (6) | + rt-1 through rt-5 | 0.385 | 3.72*** | 3.01 | 1,686 |
| (7) | Full baseline (13 vars) | 0.385 | 3.73*** | 3.01 | 1,686 |

$$
\beta_{RR}
$$

$$
t_{RR}
$$

$$
R^{2}\left(\%\right)
$$

$$
N
$$

$$
1.91^{*}
$$

$$
2.51^{**}
$$

$$
2.33^{**}
$$

$$
2.90^{***}
$$

$$
+\operatorname{RR}_{t-1},\operatorname{RR}_{t-2}
$$

$$
3.28^{***}
$$

$$
+r_{t-1}through r_{t-5}
$$

$$
3.72^{***}
$$

$$
3.73^{***}
$$

This table reports the RR coefficient and *t*-statistic as regressors are added
incrementally to the predictive regression for daily Bitcoin returns. Stage (1) is the
univariate model. Each subsequent stage adds the listed variables to the previous
specification. Stage (7) is the full baseline (Eq. (4)). Daily observations at 03:00 UTC
(25D_90D specification). *N* drops at Stage (3) due to the 36-day RV warm-up.
t-statistics based on Newey–West (1987) standard errors with 5 lags. <sup>∗∗∗</sup>, <sup>∗∗</sup>, and <sup>∗</sup>
denote statistical significance at the 1%, 5%, and 10% levels, respectively.

Table 4.5: Robustness: t<sub>RR</sub> for Significant Specifications at Daily Horizon

$$
t_{RR}
$$

| Spec | Daily tRR |
| --- | --- |
| 25D_90D | 3.73*** |
| 25D_60D | 3.63*** |
| 25D_30D | 4.00*** |
| 25D_180D | 3.36*** |
| 25D_14D | 2.53** |
| 10D_30D | 3.79*** |
| 10D_60D | 3.30*** |
| 10D_90D | 3.40*** |
| 10D_180D | 2.83*** |
| 10D_14D | 2.98*** |
| Sig. 5% at daily | 10/14 |

$$
t_{RR}
$$

$$
3.73^{***}
$$

$$
3.63^{***}
$$

$$
4.00^{***}
$$

$$
25D_{-}
$$

$$
3.36^{***}
$$

$$
25D_{-}14D
$$

$$
2.53^{**}
$$

$$
3.79^{***}
$$

$$
3.30^{***}
$$

$$
3.40^{***}
$$

$$
2.83^{***}
$$

$$
10D\_14D
$$

$$
2.98^{***}
$$

$$
\mathrm{Sig.5\%}
$$

$$
10/14
$$

This table reports the *t*-statistic on RR for each specification that reaches 5%
significance at the daily horizon. Bold denotes the primary specification. The baseline
model (Eq. (4)) is estimated separately for each of 14 delta/maturity combinations.
Four specifications are omitted (10D_7D, 10D_365D, 25D_7D, 25D_365D): not
significant at 5% at the daily horizon. Full 14-spec grid available in Appendix A.4.
Daily observations at 03:00 UTC. *t*-statistics based on Newey–West (1987) standard
errors with 5 lags. <sup>∗∗∗</sup>, <sup>∗∗</sup>, and <sup>∗</sup> denote statistical significance at the 1%, 5%, and 10%
levels, respectively.

---

**Table 4.6:** Asymmetric Decomposition of RR Signal (25D_90D, Daily)

|  | (1) Linear Coeff. | (1) Linear t-stat | (2) Non-linear Coeff. | (2) Non-linear t-stat |
| --- | --- | --- | --- | --- |
| RR+ | 0.431*** | (3.86) | 0.497*** | (3.36) |
| RR- | -0.358*** | (-3.34) | -0.398*** | (-2.99) |
| (RR+)2 |  |  | -0.011 | (-0.66) |
| (RR-)2 |  |  | 0.003 | (0.67) |
| BF | 0.197 | (1.48) | 0.195 | (1.42) |
| Controls | Yes (11 vars) |  | Yes (11 vars) |  |
| N | 1,686 |  | 1,686 |  |
| R2 (%) | 3.09 |  | 3.18 |  |
| Adj R2 (%) | 2.28 |  | 2.25 |  |

$$
\mathrm{RR^{+}}
$$

$$
0.431^{***}
$$

$$
-0.358^{***}
$$

$$
(\mathrm{RR^{+})^{2}}
$$

$$
\mathrm{(RR^{-})^{2}}
$$

$$
R^{2}\left(\%\right)
$$

$$
R^{2}\left(\%\right)
$$

This table reports OLS coefficient estimates from predictive regressions of daily
Bitcoin log returns (in percentage points) on decomposed risk-reversal components.
RR<sup>+</sup> = max(RR,0) captures bullish skew; RR<sup>−</sup> = max(−RR,0) captures bearish
skew. Column (1) is a linear decomposition; Column (2) adds quadratic terms to test
for non-linearity. Controls: RV, Funding, RR<sub>t−1</sub>, RR<sub>t−2</sub>, r<sub>t−1</sub> through r<sub>t−5</sub>, Volume,
OI. The sample consists of daily observations at 03:00 UTC from April 2021 through
December 2025. *t*-statistics based on Newey–West (1987) standard errors with 5 lags
∗
are reported in parentheses. <sup>∗∗∗</sup>, <sup>∗∗</sup>, and denote statistical significance at the 1%, 5%,
and 10% levels, respectively.

$$
\mathrm{RR^{+}=\max(RR,0)}
$$

$$
\mathrm{RR}^{-}=\max(-\mathrm{RR},0)
$$

$$
\mathrm{RR}_{t-1},\mathrm{RR}_{t-2},r_{t-1}
$$

$$
r_{t-5}
$$

**Table 4.7:** Signal Persistence by Forward Return Block

| Block | βRR | tRR | βBF | tBF | Cum. βRR | Cum. βBF |
| --- | --- | --- | --- | --- | --- | --- |
| Day 0–1 | 0.385*** | (3.73) | 0.258** | (2.34) | 0.385 | 0.258 |
| Day 1–2 | -0.006 | (-0.06) | 0.192* | (1.77) | 0.379 | 0.450 |
| Day 2–3 | 0.003 | (0.03) | 0.205* | (1.91) | 0.382 | 0.656 |
| Day 3–4 | 0.035 | (0.41) | 0.189* | (1.88) | 0.417 | 0.845 |
| Day 4–5 | 0.134* | (1.89) | 0.210** | (2.10) | 0.551 | 1.055 |
| Day 5–6 | 0.069 | (0.89) | 0.157 | (1.53) | 0.620 | 1.212 |

$$
\hat{\beta}_{RR}
$$

$$
t_{RR}
$$

$$
\hat{\beta}_{BF}
$$

$$
t_{BF}
$$

$$
\hat{\beta}_{RR}
$$

$$
\hat{\beta}_{BF}
$$

$$
0.258^{**}
$$

$$
0.192^{*}
$$

$$
0.205^{\ast}
$$

$$
0.189^{*}
$$

$$
0.210^{**}
$$

This table reports individual and cumulative RR and BF coefficients from predictive
regressions of non-overlapping forward daily returns on the baseline model at time *t.*

Each row corresponds to a separate regression where the dependent variable is the
return over days *k* to *k* + 1 ahead (*k* = *0,1,...,5).* The cumulative coefficient is the
running sum of individual block coefficients. Day 0–1 is the one-day-ahead prediction
corresponding to the baseline return window (identical to Column (4) of Table 4.3).

$$
k+1
$$

$$
(k=0,1,\ldots,5)
$$

RR is significant only in the Day 0–1 block; subsequent blocks are individually
insignificant (except Day 4–5 at 10%). BF shows persistent marginal significance
across blocks. Both cumulative series remain positive and generally increase with no

reversal. *N ≈* 1,685 per block. Daily observations at 03:00 UTC (25D_90D
specification). *t*-statistics based on Newey–West (1987) standard errors with 5 lags.
<sup>∗∗∗</sup>, <sup>∗∗</sup>, and <sup>∗</sup> denote statistical significance at the 1%, 5%, and 10% levels, respectively.

---

**Table 4.8:** Interaction Effects and State-Dependency (25D_90D, Daily)

**Panel A: Interaction Effects**

|  | (1) DVOL Coeff. | (1) DVOL t | (2) Spread Coeff. | (2) Spread t | (3) OI Coeff. | (3) OI t | (4) RV Coeff. | (4) RV t |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RR | 0.466*** | (4.27) | 0.364*** | (3.29) | 0.377*** | (3.63) | 0.449*** | (4.00) |
| Moderator | 0.003 | (0.46) | -0.010 | (-0.26) | 0.001 | (0.13) | -7.828 | (-1.59) |
| RR × Mod. | -0.001 | (-1.38) | 0.006 | (0.59) | 0.001 | (0.54) | -1.975 | (-1.38) |
| R2 (%) | 3.14 |  | 3.06 |  | 3.02 |  | 3.12 |  |
| Adj R2 (%) | 2.27 |  | 2.19 |  | 2.21 |  | 2.31 |  |

$$
0.466^{***}
$$

$$
R^{2}\left(\%\right)
$$

$$
R^{2}
$$

**Panel B: State-Dependency**

|  | Model A: Dtail, Dextreme Coeff. | Model A: Dtail, Dextreme t |
| --- | --- | --- |
| RR | 0.382*** | (3.61) |
| Dtail × RR | 0.043 | (1.12) |
| Dextreme × RR | -0.002 | (-0.06) |
| R2 (%) | 3.19 |  |
| Adj R2 (%) | 2.21 |  |

$$
D_{tail},
$$

$$
D_{extreme}
$$

$$
D_{tail}\times RR
$$

$$
D_{extreme}\times RR
$$

$$
R^{2}\left(\%\right)
$$

**Panel A** reports OLS coefficient estimates from predictive regressions of daily Bitcoin
log returns (in percentage points) on RR, a moderator variable, and their interaction,
added to the baseline model. Each column is a separate regression. Moderators: (1)
DVOL = Deribit implied volatility index; (2) Spread = RR bid–ask spread (90-day);
(3) OI = total open interest; (4) RV = realised volatility. BF and remaining baseline
controls included but not shown. **Panel B** reports estimates from regressions with
distributional state dummies. D<sub>core</sub>: RR in 30th–70th percentile (90-day rolling
window). D<sub>tail</sub>: RR in 10th–30th or 70th–90th percentile. Dextreme: RR below 10th
or above 90th percentile. Models B (D<sub>core</sub>) and C (D<sub>non-core</sub>) also tested; both
interaction terms insignificant. *N* = 1,686 daily observations at 03:00 UTC from April
2021 through December 2025. *t*-statistics based on Newey–West (1987) standard
errors with 5 lags. <sup>∗∗∗</sup>, <sup>∗∗</sup>, and <sup>∗</sup> denote significance at the 1%, 5%, and 10% levels.

$$
D_{core};
$$

$$
D_{tail};
$$

$$
D_{extreme};
$$

$$
(D_{core})
$$

$$
\mathbf{C}\left(D_{non-core}\right)
$$

---

**Table 4.9:** Regime Comparison: Pre-2024 vs Post-2024 Subsamples

|  | Pre-2024 (2021–2023) Coeff. | Pre-2024 (2021–2023) t-stat | Post-2024 (2024–2025) Coeff. | Post-2024 (2024–2025) t-stat |
| --- | --- | --- | --- | --- |
| RR | 0.378*** | (3.18) | 0.386** | (2.22) |
| BF | 0.487*** | (3.44) | 0.116 | (0.38) |
| RV | -6.714 | (-0.59) | -23.133 | (-1.20) |
| Funding | -7.133** | (-2.04) | 3.143 | (0.69) |
| RRt-1 | -0.304* | (-1.80) | -0.345* | (-1.70) |
| RRt-2 | -0.009 | (-0.09) | -0.027 | (-0.19) |
| rt-1 | -0.072 | (-1.63) | -0.116** | (-2.37) |
| rt-2 | 0.034 | (0.91) | 0.022 | (0.49) |
| rt-3 | 0.015 | (0.47) | -0.012 | (-0.31) |
| rt-4 | 0.002 | (0.06) | -0.042 | (-1.24) |
| rt-5 | 0.034 | (0.91) | 0.004 | (0.10) |
| Volume | -0.241 | (-0.89) | 0.006 | (0.10) |
| OI | -0.050 | (-1.07) | -0.021 | (-1.56) |
| Intercept | -0.207 | (-0.37) | 1.001 | (1.43) |
| N | 962 |  | 724 |  |
| R2 (%) | 4.58 |  | 2.80 |  |
| Adj R2 (%) | 3.27 |  | 1.02 |  |

$$
\mathrm{RR}_{t-1}
$$

$$
\mathrm{RR}_{t-2}
$$

$$
r_{t-1}
$$

$$
r_{t-2}
$$

$$
r_{t-3}
$$

$$
r_{t-4}
$$

$$
r_{t-5}
$$

$$
N
$$

$$
R^{2}\left(\%\right)
$$

$$
\mathrm{Adj}\;R^{2}\;(\%)
$$

This table reports OLS coefficient estimates from the baseline model estimated
separately on pre-2024 (April 2021 – December 2023) and post-2024 (January 2024 –

December 2025) subsamples. The dependent variable is the daily log return in
percentage points. Obs/var ratios: pre-2024 962/14 = 69:1, post-2024 724/14 = 52:1.

*N* differs from full-sample tables because controls are re-estimated within each
subsample (RV warm-up consumes 36 observations at the start of the pre-2024 regime,
plus lag construction). A Chow structural break test at January 2024 indicates that the

coefficients differ between regimes (*F* = 1.76, *p* = 0.040). *t*-statistics based on
Newey–West (1987) standard errors with 5 lags are reported in parentheses. <sup>∗∗∗</sup>, <sup>∗∗</sup>,
and <sup>∗</sup> denote statistical significance at the 1%, 5%, and 10% levels, respectively.

**Table 4.10:** Chow Test: Structural Break at January 2024 (25D_90D, Daily)

| Horizon | F-stat | p-value | Npre | Npost | k |
| --- | --- | --- | --- | --- | --- |
| Daily | 1.76** | 0.040 | 962 | 724 | 14 |

$$
F-\mathrm{stat}
$$

$$
N_{pre}
$$

$$
N_{post}
$$

$$
1.76^{**}
$$

$$
k
$$

Chow test performed on the daily series at the primary daily horizon. *k* = number of
∗
parameters (thirteen regressors + intercept). HAC (Newey–West, 5 lags). <sup>∗∗∗</sup>, <sup>∗∗</sup>, and
denote statistical significance at the 1%, 5%, and 10% levels, respectively.

---

**Table 4.11:** Regime Boundary Sensitivity: Alternative Cutoff Dates (25D_90D, Daily)

| Cutoff | Pre R2 | Post R2 | Decline | Pre N | Post N | Pre tRR | Post tRR |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Jul 2023 | 5.85% | 2.01% | -3.84pp | 779 | 907 | 3.65*** | 1.94* |
| Oct 2023 | 5.39% | 2.78% | -2.61pp | 871 | 815 | 3.50*** | 1.75* |
| Jan 2024 | 4.58% | 2.80% | -1.78pp | 962 | 724 | 3.18*** | 2.22** |
| Apr 2024 | 4.07% | 1.88% | -2.19pp | 1,053 | 633 | 3.31*** | 1.66* |
| Jul 2024 | 4.15% | 1.77% | -2.38pp | 1,144 | 542 | 3.57*** | 0.84 |

$$
R^{2}
$$

$$
R^{2}
$$

$$
t_{RR}
$$

$$
t_{RR}
$$

$$
3.65^{***}
$$

$$
1.94^{*}
$$

$$
3.50^{***}
$$

$$
1.75^{*}
$$

$$
3.18^{***}
$$

$$
2.22^{**}
$$

$$
3.31^{***}
$$

$$
1.66^{*}
$$

$$
3.57^{***}
$$

This table reports the baseline model estimated on pre/post subsamples defined by five
alternative regime cutoff dates. The pre > post *R²* decline is consistent across all
cutoffs. January 2024 balances subsample sizes and coincides with significant market
structure changes. RR is significant at 1% in the pre-2024 subsample across all cutoffs.
Post-2024 significance attenuates progressively with later cutoffs. Daily observations

$$
R^{2}
$$

at 03:00 UTC (25D_90D specification). *t*-statistics based on Newey–West (1987)
standard errors with 5 lags. <sup>∗∗∗</sup>, <sup>∗∗</sup>, and <sup>∗</sup> denote statistical significance at the 1%, 5%,
and 10% levels, respectively.

**Table 4.12:** Out-of-Sample *R²:* Univariate RR Model (25D_90D, Daily)

$$
R^{2};
$$

| Model | OOS R2 | Months R2 > 0 |
| --- | --- | --- |
| RR only (1 var) | 0.093% | 25/45 (56%) |

$$
R^{2}
$$

$$
R^{2}>0
$$

This table reports out-of-sample *R²* from an expanding-window prediction exercise
using the univariate RR model. OOS R² = 1 − SSE<sub>oos</sub>/SST<sub>oos</sub>, benchmarked against

$$
R^{2}
$$

$$
R^{2}=1-SSE_{0os}/SST_{0os}
$$

the expanding historical mean [9]. Daily predictions at 03:00 UTC. Following
Campbell and Thompson [9], the OOS test uses the univariate specification to avoid
the overfitting that typically degrades multivariate OOS performance.

**Table 4.13:** Cumulative OOS *R²:* Pre-2024 vs Post-2024 Prediction Months

$$
R^{2}
$$

| Prediction period | Cum. OOS R2 | Monthly mean | Months > 0 |
| --- | --- | --- | --- |
| Pre-2024 (Apr 2022 – Dec 2023) | -0.190% | -0.167% | 10/21 (48%) |
| Post-2024 (Jan 2024 – Dec 2025) | 0.426% | 0.323% | 15/24 (63%) |
| Full period | 0.093% | 0.094% | 25/45 (56%) |

$$
R^{2}
$$

$$
>0
$$

This table reports cumulative out-of-sample *R²* for the univariate RR model, split by
pre-2024 and post-2024 prediction months. OOS *R²* benchmarked against the
expanding historical mean [9]. Daily predictions at 03:00 UTC (25D_90D
specification).

$$
R^{2}
$$

$$
R^{2}
$$

---

# Chapter 5

## Discussion

This chapter interprets the findings from the previous chapter, reconciles them
with the broader literature and discusses their assumptions and limitations.

### 5.1 Economic Interpretation

The main finding is that the Bitcoin RR spread, which measures the directional
skew of the implied volatility smile, predicts daily Bitcoin returns at the 1%
significance level after controlling for a wide set of factors. The coefficient is
positive, implying that when options markets price upside risk more richly than
downside protection, subsequent Bitcoin returns tend to be positive. The RR coefficient increases from 0.030 (univariate) to 0.385 (full baseline); as discussed
in Section 4.3.1, this increase is driven by the inclusion of lagged RR, which
transforms the regressor from the RR level to the RR innovation. The innovation interpretation applies to all subsequent regressions, which always include
lagged RR controls.

Easley, O’Hara and Srinivas [1] and Pan and Poteshman [2] established the
informed-trading channel for equity options, and our results are consistent with
a comparable mechanism operating in Bitcoin. Informed traders prefer options
over spot to express directional views, given their leverage, asymmetric payoffs
and flexibility in structuring returns. When traders net buy OTM calls or net sell OTM puts, call IV rises relative to put IV, increasing the RR spread. This
information may then be incorporated into Bitcoin spot prices, predominantly
within one trading day.

Three features of the results support this interpretation.

First, the prediction signal persists without reversal. The primary predictive
effect is concentrated in the first day, with individual forward-return blocks beyond day one insignificant after Bonferroni correction. However, cumulative
return regressions show that RR remains significant at all horizons through day
six, with generally increasing coefficients and no sign reversal. This pattern is
consistent with information content rather than temporary price pressure: one
might expect subsequent reversal if the effect were driven primarily by transient
hedging or inventory pressure [6].

Second, the signal is approximately symmetric. Decomposing RR into positive (RR<sup>+</sup>) and negative (RR<sup>−</sup>) components shows that both predict returns
(t<sub>RR</sub>+ = 3.86, t<sub>RR</sub>− = −3.34), with coefficient magnitudes in a ratio of approximately 1.20. This symmetry supports an informed-trading interpretation
in which traders respond to both bullish and bearish information, rather than a
unidirectional effect such as leverage or crash risk.

$$
(RR^{+})
$$

$$
t_{RR^{+}}=3.86,t_{RR^{-}}=-3.34
$$

Third, BF is itself a significant predictor of returns (*t* = 2.13 in a univariate
regression). In the multivariate framework, both RR and BF remain significant,
with the RR *t*-statistic increasing from 1.91 (univariate) to 2.51 (with BF) to
3.73 (full baseline) as controls are added. The joint predictive power of both
volatility smile regressors is consistent with Carr and Wu [5], who decompose
the implied volatility surface into symmetric and asymmetric components, each
capturing distinct risk premia.

---

### 5.2 Signal Attenuation and Market Efficiency

The regime comparison in the previous chapter shows that both RR and BF are
significant in the pre-2024 regime (RR *t* = 3.18, BF *t* = 3.44, *R²* = 4.58%). In the
post-2024 period, RR weakens to 5% significance (*t* = 2.22) and BF becomes
insignificant (*t* = 0.38), with *R²* declining to 2.80%. A Chow test provides
evidence of a structural break (*F* = 1.76, *p* = 0.040).

$$
t=3.44,R^{2}=4.58\%
$$

$$
(t=0.38)
$$

$$
R^{2}
$$

Around the start of 2024, several significant developments coincided with
changes in the structure of the crypto market: the approval of spot Bitcoin ETFs
by US regulators, a sustained Bitcoin bull market, and other regulatory changes
associated with broader institutional acceptance of Bitcoin as an investible asset
class.

Fama’s [20] seminal formulation of the EMH treats efficiency as a static
property. Markets are categorised as weak-form, semi-strong or strong-form
efficient, with prices fully reflecting available information; any observed predictability is attributed to risk premia or statistical artefacts that dissipate over
time. However, this framework does not specify a mechanism for how efficiency
evolves. Lo’s [7] adaptive markets hypothesis (AMH) instead conceptualises
efficiency as a dynamic, evolutionary process shaped by market participants,
technology and regulatory conditions.

In the pre-2024 period, the Bitcoin options market was less developed and
dominated by crypto-native participants. Regulatory frameworks were fragmented and uneven across jurisdictions, and institutional arbitrage infrastructure
was limited. Publicly observable options-implied signals such as RR exhibited
statistically significant predictability in this environment.

The post-2024 period presents a contrasting environment. The approval of
spot Bitcoin ETFs in January 2024 was accompanied by increased institutional
participation and professional market-making activity, a sustained bull market,
and broader regulatory developments associated with institutional acceptance
of Bitcoin as an investible asset class. These structural developments coincided with a deterioration of the BTC volatility smile predictive signals, a pattern
consistent with the adaptive markets hypothesis.

Bitcoin options provide a rare setting in which the evolution of market efficiency can be observed in compressed time, unfolding over a few years rather
than decades.

### 5.3 Limitations

This study is subject to several limitations that should be considered when interpreting the results:

**Single-exchange data.** The analysis relies exclusively on Deribit. Although
Deribit accounts for over 90% of Bitcoin options trading volume and OI, other
exchanges, such as the Chicago Mercantile Exchange (CME), are also significant. The behaviour of the RR spread on CME options may differ due to variations in participant composition, margin requirements and regulatory regimes.
A cross-exchange comparison would help determine whether the signal is specific to Deribit or reflects broader informational properties of Bitcoin options.

**Low absolute** *R².* The baseline regression explains 3.01% of daily return
variation. While this is comparable to results in the equity and FX literature, it
implies that the vast majority of return variation is driven by other factors. While
the RR coefficient is statistically significant, the low *R²* implies that realised
outcomes would remain highly variable on a day-to-day basis.

$$
R^{2}
$$

$$
R^{2}
$$

**Lack of transaction cost analysis.** The study does not explicitly model
transaction costs, slippage or market impact. Given the relatively lower liquidity
of options markets compared with spot markets, these factors may materially
affect the economic significance of the results.

**Potential omitted variables.** The baseline model includes thirteen regressors selected on theoretical grounds, but additional factors such as order book
imbalance or exchange-specific mechanisms may also be relevant. Although

---

OOS validation mitigates this concern, it cannot fully eliminate the possibility
of omitted variable bias.

---

## Chapter 6

## Conclusion

### 6.1 Summary of Contributions

We make two contributions to the literature on options-implied information and
return predictability.

First, we provide evidence that Bitcoin options RR and BF spreads predict
future Bitcoin returns. In the primary configuration (25-delta, 90-day), RR is
significant at the 1% level (*t* = 3.73) in a thirteen-variable baseline regression,
while BF is also a significant predictor at the 5% level (*t* = 2.34). The RR *t*-
statistic increases from 1.91 (univariate) to 2.51 (with BF) to 3.73 (full baseline)
as controls are added. The sample spans April 2021 to December 2025 using
Deribit options data. Robustness tests across a wide range of delta–maturity
configurations show that the RR signal remains significant in the majority of
cases. The result is also robust to controls including RV, perpetual funding rates,
lagged predictors, trading volume and OI.

Second, we document regime dependence in the predictive signal after January 2024. In the pre-2024 period, both RR (*t* = 3.18) and BF (*t* = 3.44) are
strongly significant, with *R²* = 4.58%. Post-2024, RR remains significant at 5%
(*t* = 2.22) but BF becomes insignificant (*t* = 0.38), with *R²* declining to 2.80%. A
Chow test provides evidence of a structural break (*F* = 1.76, *p* = 0.040). Around

$$
R^{2}=4.58\%
$$

$$
R^{2}
$$ the start of 2024, several significant developments coincided with changes in
the structure of the crypto market: the approval of spot Bitcoin ETFs by US
regulators, a sustained Bitcoin bull market, and other regulatory changes associated with broader institutional acceptance of Bitcoin as an investible asset
class. These structural developments coincided with a deterioration of the BTC
volatility smile predictive signals, a pattern consistent with the adaptive markets
hypothesis [7].

### 6.2 Future Research

We propose several extensions to this work.

Ethereum options on Deribit exhibit comparable liquidity and history to
Bitcoin. Extending the analysis to Ethereum RR would allow assessment of
whether the predictive channel varies across assets. The SEC approved spot
Ethereum ETF listing rule changes in May 2024, with trading commencing
in July 2024, providing a natural setting to test the regime hypothesis using
Ethereum options-implied predictors.

A related extension is to examine the effects of sequential regulatory events
on the predictability of options-implied signals. Following the approval of spot
Bitcoin ETFs, the SEC approved generic listing standards for commodity-based
trust shares in September 2025, potentially facilitating spot ETF listings for additional digital assets. Many of these assets have corresponding options markets on Deribit. Given the sequential nature of these approvals, the impact of
such events may diminish with each successive listing. Future research could
measure this effect as a proxy for the speed of information diffusion in crypto
markets relative to traditional asset classes.

Although trading volumes for CME Bitcoin options increased following
ETF approval, OI remains substantially smaller than on Deribit (approximately
USD 4.5B vs. USD 46B as of December 2025).¹ CME primarily serves reg-

¹Deribit OI from Laevitas; CME OI from CME Group.

---

ulated US institutional participants, whereas Deribit caters to a broader global
client base. A cross-exchange comparison would help determine whether the
observed signal reflects Deribit-specific dynamics or a more general property of
Bitcoin options markets.

Finally, further OOS testing of the adaptive markets interpretation beyond
December 2025 would be informative. Continued attenuation of the predictive
signal would support the AMH view of increasing market efficiency, while a reemergence of predictability during periods of stress or structural change would
reinforce the notion that efficiency evolves with market conditions.

---

## References

[1] D. Easley, M. O’Hara, P.S. Srinivas, Option volume and stock prices: evidence on
where informed traders trade, J. Finance. 53 (1998) 431–465. https://doi.org/10.1111/
0022-1082.194060.

[2] J. Pan, A.M. Poteshman, The information in option volume for future stock prices,
Rev. Financ. Stud. 19 (2006) 871–908. https://doi.org/10.1093/rfs/hhj024.

[3] Y. Xing, X. Zhang, R. Zhao, What does the individual option volatility smirk tell
us about future equity returns?, J. Financ. Quant. Anal. 45 (2010) 641–662. https:
//doi.org/10.1017/S0022109010000220.

[4] M. Cremers, D. Weinbaum, Deviations from put-call parity and stock return predictability, J. Financ. Quant. Anal. 45 (2010) 335–367. https://doi.org/10.1017/
S002210901000013X.

[5] P. Carr, L. Wu, Variance risk premiums, Rev. Financ. Stud. 22 (2009) 1311–1341.
https://doi.org/10.1093/rfs/hhn038.

[6] H. Hong, J.C. Stein, A unified theory of underreaction, momentum trading, and
overreaction in asset markets, J. Finance. 54 (1999) 2143–2184. https://doi.org/10.
1111/0022-1082.00184.

[7] A.W. Lo, The adaptive markets hypothesis, J. Portfol. Manag. 30 (2004) 15–29.
https://doi.org/10.3905/jpm.2004.442611.

[8] I. Welch, A. Goyal, A comprehensive look at the empirical performance of equity
premium prediction, Rev. Financ. Stud. 21 (2008) 1455–1508. https://doi.org/10.1093/
rfs/hhm014.

---

[9] J.Y. Campbell, S.B. Thompson, Predicting excess stock returns out of sample: can
anything beat the historical average?, Rev. Financ. Stud. 21 (2008) 1509–1531. https:
//doi.org/10.1093/rfs/hhm055.
[10] J.W. Jurek, *Option-Implied Tail Risk and the Cross-Section of Equity Premium*
[working paper], 2014.
[11] F. Black, Fact and fantasy in the use of options, Financ. Anal. J. 31 (1975) 36–41.
https://doi.org/10.2469/faj.v31.n4.36.
[12] T.G. Bali, A. Hovakimian, Volatility spreads and expected stock returns, Manag.
Sci. 55 (2009) 1797–1812. https://doi.org/10.1287/mnsc.1090.1063.
[13] J. Conrad, R.F. Dittmar, E. Ghysels, Ex ante skewness and expected stock returns,
J. Finance. 68 (2013) 85–124. https://doi.org/10.1111/j.1540-6261.2012.01795.x.
[14] B.J. An, A. Ang, T.G. Bali, N. Cakici, The joint cross section of stocks and options,
J. Finance. 69 (2014) 2279–2337. https://doi.org/10.1111/jofi.12181.
[15] A.M. Malz, Estimating the probability distribution of the future exchange rate from
option prices, J. Derivatives. 5 (1997) 18–36. https://doi.org/10.3905/jod.1997.407988.
[16] G. Galati, W.R. Melick, Perceived Central Bank Intervention and Market Expectations: An Empirical Study of the Yen/Dollar Exchange Rate, 1993–96, BIS Working
Paper 77, Bank for International Settlements.
[17] P. Augustin, D. Chen, J. Gao, Z. Song, Reaching for the crypto premium, J. Financ.
Econ. 150 (2023) 103730.
[18] I. Makarov, A. Schoar, Trading and arbitrage in cryptocurrency markets, J. Financ.
Econ. 135 (2020) 293–319. https://doi.org/10.1016/j.jfineco.2019.07.001.
[19] C. Alexander, J. Choi, H. Park, S. Sohn, BitMEX bitcoin derivatives: price discovery, informational efficiency, and hedging effectiveness, J. Futures Markets. 40 (2020)
23–43. https://doi.org/10.1002/fut.22050.
[20] E.F. Fama, Efficient Capital Markets: a review of theory and empirical work, J.
Finance. 25 (1970) 383–417. https://doi.org/10.2307/2325486.
[21] S.J. Henkel, J.S. Martin, F. Nardari, Time-varying short-horizon predictability, J.

---

Financ. Econ. 99 (2011) 560–580. https://doi.org/10.1016/j.jfineco.2010.09.008.
[22] W.K. Newey, K.D. West, A simple, positive semi-definite, heteroskedasticity and
autocorrelation consistent covariance matrix, Econometrica. 55 (1987) 703–708. https:
//doi.org/10.2307/1913610.
[23] W.K. Newey, K.D. West, Automatic lag selection in covariance matrix estimation,
Rev. Econ. Stud. 61 (1994) 631–653. https://doi.org/10.2307/2297912.

---

## Appendix A

## Appendix

### A.1 Primary Specification Selection

The primary specification (25D_90D) is motivated by two economic considerations:

• **Delta moneyness.** The 25-delta strike is the industry standard for quoting
risk reversals in FX and equity options markets [5,10]. It captures OTM
directional positioning while approximating at-the-money levels for adequate Deribit liquidity. Deeper OTM options (10-delta) have wider bid–
ask spreads and thinner order books, leading to measurement noise.

• **Day tenor.** The 90-day maturity paradigm aligns with institutional positioning horizons (i.e. quarterly portfolio rebalancing cycles, regulatory reporting dates and structured product roll schedules). Shorter tenors (7–14
days) reflect transient hedging demand rather than persistent directional
views. Longer tenors (180–365 days) suffer from illiquidity on Deribit
and capture structural term–premium effects rather than directional sentiment.

The empirical results are consistent with these priors: 25D_90D yields *R²* =
3.01% and *t* = 3.73 at the daily horizon, and significance at 10 of 14 specifica-

$$
R^{2}=
$$ tions clusters in the 30D–90D maturity band with the effect extending to 180D
(Table A.3).

10D_90D serves as a delta robustness check, indicating that the signal extends to deeper OTM strikes and supporting the tail-risk interpretation (*t* = 3.40
at the daily horizon).

### A.2 Lagged Return Sensitivity

The baseline model includes five lagged daily returns (r<sub>t−1</sub> through r<sub>t−5</sub>) as
standard controls for return autocorrelation. To verify that the RR signal is
robust to the number of lagged returns, we estimate the baseline model with
zero to five lagged daily returns.

$$
(r_{t-1}
$$

$$
r_{t-5})
$$

**Table A.1:** Sensitivity of Baseline Model to Lagged Daily Returns (25D_90D)

| Model | tRR | R2 (%) | trt-1 | Lags 2-5 | N |
| --- | --- | --- | --- | --- | --- |
| No ret lags (8 vars) | 3.29*** | 2.21 | — | — | 1,686 |
| + 1 lag | 3.73*** | 2.85 | -2.44** | — | 1,686 |
| + 2 lags | 3.70*** | 2.93 | -2.38** | all insig | 1,686 |
| + 3 lags | 3.72*** | 2.94 | -2.37** | all insig | 1,686 |
| + 4 lags | 3.76*** | 2.95 | -2.39** | all insig | 1,686 |
| + 5 lags (baseline) | 3.73*** | 3.01 | -2.38** | all insig | 1,686 |

$$
t_{RR}
$$

$$
R^{2}\left(\%\right)
$$

$$
t_{r_{t-1}}
$$

$$
3.29^{***}
$$

$$
3.73^{***}
$$

$$
-2.44^{**}
$$

$$
3.70^{***}
$$

$$
-2.38^{**}
$$

$$
3.72^{***}
$$

$$
-2.37^{**}
$$

$$
3.76^{***}
$$

$$
-2.39^{**}
$$

$$
3.73^{***}
$$

$$
-2.38^{**}
$$

This table reports the sensitivity of the baseline model to the number of lagged daily
returns included as regressors. “No ret lags (8 vars)” omits all lagged returns. “+ 5 lags
(baseline)” is the specification adopted in the manuscript. Only the first lag is
individually significant; lags two through five are individually and jointly insignificant
across all configurations. The RR *t*-statistic is stable across all lag specifications (*t*
ranges from 3.29 to 3.76), indicating that the signal is not an artefact of return
autocorrelation. Daily observations at 03:00 UTC (25D_90D specification). *t*-statistics
based on Newey–West (1987) standard errors with 5 lags. <sup>∗∗∗</sup>, <sup>∗∗</sup>, and <sup>∗</sup> denote
statistical significance at the 1%, 5%, and 10% levels, respectively.

Only the first lag is individually significant (*t* = −2.44); lags two through
five are insignificant across all configurations. The RR *t*-statistic is stable across
all lag specifications, ranging from 3.29 (no lagged returns) to 3.76 (four lags).
Including all five lags is standard practice in return predictability regressions to
ensure that serial dependence in the return series is fully absorbed. The stability
of the RR coefficient indicates that the predictive signal is robust to the choice of lag length.

### A.3 RR Innovation Statistics

The RR innovation is the residual νˆ<sub>t</sub> from the following AR(2) regression estimated over the full sample:

$$
\hat{\nu}_{t}
$$

$$
RR_{t}=c+\phi_{1}RR_{t-1}+\phi_{2}RR_{t-2}+\nu_{t}
$$

(A.1)

Table A.2 reports the estimated coefficients, the standard deviation of the RR innovation (νˆ<sub>t</sub>) and the corresponding economic significance estimates discussed
in Section 4.3.1.

$$
(\hat{\nu}_{t})
$$

**Table A.2:** RR Innovation: Descriptive Statistics and Economic Significance

| Panel A: RR level vs. innovation |  |  |
| --- | --- | --- |
| σ(RR level) |  | 5.034 |
| σ(RR innovation) |  | 1.056 |
| AR(2) R2 |  | 95.6% |
| AR(2) φ1 |  | 0.961 |
| AR(2) φ2 |  | 0.016 |
| N (AR(2) estimation) |  | 1,721 |
| Panel B: Economic significance |  |  |
| Column (1): βRR × σ(RR level) | 0.030 × 5.034 = 15 bps/day |  |
| Column (4): βRR × σ(RR innovation) | 0.385 × 1.056 = 41 bps/day |  |

$$
\mathrm{AR}(2)R^{2}
$$

$$
\mathrm{AR}(2)\hat{\phi}_{1}
$$

$$
\mathrm{AR}(2)\hat{\phi}_{2}
$$

$$
N\left(AR(2)\right.
\hat{\beta}_{R R}\times\sigma(\mathrm{RR}\;\mathrm{level})
$$

$$
0.030\times5.034=15\mathrm{~bps/day}
$$

$$
\hat{\beta}_{R R}\times\sigma(\mathrm{R R\;i m n o v a t i o n})
$$

$$
0.385\times1.056=41\mathrm{~bps/day}
$$

Panel A reports summary statistics for the RR level series and its AR(2) innovation as
defined in Eq. (A.1). Panel B reports economic significance as the product of the
estimated RR coefficient and the relevant standard deviation. Column (1) uses the
univariate coefficient with the standard deviation of the RR level (total effect).
Column (4) uses the baseline coefficient with the standard deviation of the RR
innovation (partial effect, conditional on all baseline controls). The partial effect is
larger because other controls absorb confounding variation that attenuates the
univariate estimate.

---

### A.4 Full Robustness Grid

Table A.3: Full Robustness Grid: t<sub>RR</sub> (14 Specifications, Daily Horizon)

$$
t_{RR}
$$

| Spec | Daily tRR |
| --- | --- |
| 10-delta specifications |  |
| 10D_7D | 1.80* |
| 10D_14D | 2.98*** |
| 10D_30D | 3.79*** |
| 10D_60D | 3.30*** |
| 10D_90D | 3.40*** |
| 10D_180D | 2.83*** |
| 10D_365D | — |
| 25-delta specifications |  |
| 25D_7D | — |
| 25D_14D | 2.53** |
| 25D_30D | 4.00*** |
| 25D_60D | 3.63*** |
| 25D_90D | 3.73*** |
| 25D_180D | 3.36*** |
| 25D_365D | — |
| Sig. 5% | 10/14 |

$$
1.80^{\ast}
$$

$$
2.98^{***}
$$

$$
3.79^{***}
$$

$$
3.30^{***}
$$

$$
3.40^{***}
$$

$$
2.83^{***}
$$

$$
2.53^{**}
$$

This table reports the *t*-statistic on RR from the baseline model estimated for each of
14 delta/maturity specifications at the daily horizon. Bold denotes the primary
specification. “—” indicates *p* > 0.10. Daily observations at 03:00 UTC. *t*-statistics
based on Newey–West (1987) standard errors with 5 lags. <sup>∗∗∗</sup>, <sup>∗∗</sup>, and <sup>∗</sup> denote
statistical significance at the 1%, 5%, and 10% levels, respectively.

$$
p>0.10
$$

### A.5 Daily Observation Time and Time-of-Day Ro- bustness

The daily observation is taken at 03:00 UTC. This choice is motivated economically, not statistically, for the following reasons:

• 03:00 UTC falls after Deribit’s end-of-day reset, avoiding rebalancing
noise around the daily settlement;

• The Deribit 08:00 UTC funding settlement falls within each forward daily
return window; and

---

• The subsequent daily window spans the Asian and European trading sessions before the next observation.

To verify that this choice does not drive the findings, we estimate the baseline model at all 24 possible daily starting hours.

Table A.4: Baseline t<sub>RR</sub> Distribution Across 24 Daily Starting Hours (25D_90D)

| Statistic | tRR |
| --- | --- |
| Min | 1.75 |
| Mean | 3.24 |
| Max | 5.61 |
| All significant at 5%? | 23/24 |

$$
t_{RR}
$$

This table reports the distribution of the RR *t*-statistic from the baseline model
estimated at each of 24 possible daily starting hours (25D_90D specification). Of the
24 hours, 23 produce results significant at the 5% level, indicating that the choice of
03:00 UTC does not drive the finding. Daily observations from April 2021 through
December 2025. *t*-statistics based on Newey–West (1987) standard errors with 5 lags.

Of the 24 daily starting hours, 23 produce significant baseline results at the
5% level (min *t* = 1.75, mean *t* = 3.24, max *t* = 5.61). The single marginally
insignificant hour does not alter the conclusion. The 03:00 UTC observation
point was selected on economic grounds to avoid end-of-day rebalancing effects, not optimised over the 24 possible hours.

### A.6 Rolling-Window Tail Classification

The state-dependency analysis uses a strictly backward-looking rolling-window
classification to avoid look-ahead bias, as follows:

• At each day *t,* percentiles are computed over the window [*t* −90 days,t *−*
1];

• Observations are classified into mutually exclusive states:

• Core: RR in 30<sup>th</sup>–70<sup>th</sup> percentile (empirical share ≈33%)

$$
30^{th}-70^{th}
$$

$$
\approx33\%
$$

• Tail: RR in 10<sup>th</sup>–30<sup>th</sup> or 70<sup>th</sup>–90<sup>th</sup> percentile (empirical share ≈37%)

$$
10^{th}-30^{th}
$$

---

• Extreme: RR below 10<sup>th</sup> or above 90<sup>th</sup> percentile (empirical share ≈25%)

$$
10^{th}
$$

• Empirical shares sum to approximately 95% because observations in the
initial 90-day warm-up period lack a full rolling window and are left unclassified. All classified observations are retained; no data are discarded
after classification; and

• Window size robustness: primary = 90 days. Alternatives (180d, 365d)
produce qualitatively similar results.

This replaces the static within-quarter percentile approach used in the proposal,
which suffers from look-ahead bias using future observations to classify current
state. The rolling window is strictly causal: only past data informs the classification at each point.

**Table A.5:** Rolling-Window Tail Classification: Sensitivity to Window Size

| Window | tRR | tDtail × RR | tDextreme × RR | R2 (%) |
| --- | --- | --- | --- | --- |
| 90 days | 3.61*** | 1.12 | -0.06 | 3.19 |
| 180 days | 3.69*** | 1.01 | -0.67 | 3.24 |
| 365 days | 3.19*** | 1.14 | 0.24 | 3.25 |

$$
t_{RR}
$$

$$
t_{D_{tail}\times RR}
$$

$$
t_{D_{e x t r e m e}\times R R}
$$

$$
R^{2}
$$

$$
3.61^{***}
$$

$$
3.69^{***}
$$

$$
3.19^{***}
$$

This table reports the sensitivity of state-dependency results to the rolling-window size
used for percentile classification. The core RR coefficient is significant across all
window sizes; interaction terms are uniformly insignificant. Daily observations at
03:00 UTC (25D_90D specification). *t*-statistics based on Newey–West (1987)
standard errors with 5 lags. <sup>∗∗∗</sup>, <sup>∗∗</sup>, and <sup>∗</sup> denote statistical significance at the 1%, 5%,
and 10% levels, respectively.

State-dependency interactions are insignificant across all three window sizes.
The core RR signal is robust regardless of how the tail classification is constructed.

### A.7 Specification Diagnostics

High VIF for lagged RR terms is expected by design, as they are included to control for persistence (*ρ* = 0.978). Their collinearity with contemporaneous RR is
the mechanism through which they absorb lag structure; RR remains significant

---

**Table A.6:** Specification Diagnostics (25D_90D, Daily, Full Sample)

| Diagnostic | Result | Assessment |
| --- | --- | --- |
| Durbin-Watson | 2.0 | Clean (no residual autocorrelation) |
| HAC standard errors | Newey-West, 5 lags | Conservative for daily frequency |
| N (daily) | 1,686 | After RV warm-up and lag construction |
| Obs/regressor ratio | 130:1 | Adequate (\(\gg\) 10) |
| VIF: RR | 25.8 | Expected: ρRR = 0.978 |
| VIF: RRt-1, RRt-2 | 46.6, 25.6 | Expected: by design (persistence controls) |
| VIF: BF, RV | 1.5, 1.4 | Clean (no collinearity concern) |
| VIF: rt-1 through rt-5 | 1.0-1.2 | Clean (no collinearity concern) |
| VIF: Funding, Vol, OI | 1.3, 2.5, 3.1 | Clean |

$$
(\gg10)
$$

$$
\rho_{RR}=0.978
$$

$$
\mathrm{VIF:RR_{t-1},RR_{t-2}}
$$

$$
r_{t-1}
$$

$$
r_{t-5}
$$

$$
\mathrm{Vol},\mathrm{OI}
$$

This table reports specification diagnostics for the baseline model (25D_90D, daily
horizon, full sample). VIF is the variance inflation factor. High VIF for RR and its lags
is expected by design: the lagged terms are included precisely to control for
persistence (*ρ* = 0.978).

$$
(\rho=0.978)
$$

despite this collinearity. The observations-to-regressor ratio of approximately
130:1 is well above the conventional minimum of 10:1. Durbin–Watson near
2.0 indicates no residual autocorrelation; the HAC correction is a conservative
safeguard rather than a necessity.