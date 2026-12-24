---
name: carry-value-after-costs
description: "Carry, value, momentum, trend and stock anomalies after costs"
---

# Carry, value and anomalies after costs

> **Research hygiene, not a trade signal.** This skill says what the evidence supports about style premia (carry, value, momentum, trend) and published stock anomalies once trading costs, short-sale fees, replication and publication decay are counted. It never sizes or approves a position. In `sure/`, capital decisions still run through the investment research protocol, and everything here is paper research.

**Grades.** **Strong** = two or more independent sources agree, at least one read in full text. **Moderate** = one solid independent source, or industry-tied sources with partial independent support. **Weak** = abstract-only, or a single tied source with no independent support. **Contested** = credible sources disagree; both sides are given. **Definition** = a construction rule or a provider's statement about its own data, no efficacy grade. **Own judgement** marks inferences that no source states.

**Industry ties.** AQR Capital Management sells products built on carry, value, momentum and trend. Papers with AQR-affiliated authors are tied: KMPV, AMP, MOP, HOP (each author "a principal at AQR"), JKP, ILMT, FIM, the AQR data library, and DM (Moskowitz consults for AQR). A rule resting only on tied sources is graded down one step unless an independent source agrees or the tie would push against the finding. Fama and French are tied to Dimensional (value tilts); their 2021 finding cuts against value.

**Versions.** KMPV and NMV page and number references are to their NBER working papers (w19325, 2013; w20721, 2014), checked against the published abstracts; the published versions were not reachable. JKP numbers are from NBER w28432 (2021). Source keys, DOIs, read depth and screens are in `references/sources.md`.

**Lead skill.** `quantitative-research` (sure tree) stays the backtest spine. Pair this skill with `validation-design`, `leakage-audit`, `risk-metrics-calculation` and, for the write-up, `quant-strategy-tear-sheet`. `chan-algorithmic-trading` credits TSMOM to "Moskowitz-Yao-Pedersen"; the authors are Moskowitz, Ooi and Pedersen [MOP].

## 0. Hard rails (check before any rule below)

1. **A published gross premium is not an expected return.** Across 204 US stock anomalies the mean long-short return is 68 bps/month gross in-sample, 44 net of costs, 9 net post-publication, and 4 net post-publication and post-2005; the 90th-percentile anomaly nets about 6 to 10 bps [CV]. Out-of-sample returns fall 26% and post-publication 58% [MP]. Default for a published US stock anomaly: near-zero net expected return until your own net, post-publication test says otherwise. **Strong** (CV full text; MP independent).
2. **Report gross and net side by side, with turnover.** Every backtest output states gross return, one-sided monthly turnover, cost per unit traded, net return and the break-even cost (gross spread divided by traded volume). A strategy with no turnover number is not evaluated. **Own judgement**, built on NMV's turnover taxonomy (2.2).
3. **AQR library series are hypothetical, not live or investable, and AQR rewrites their full history on every update** [AQR-lib; AQR-TSMOM]. The Century of Factor Premia file states its returns are "gross of trading costs and fees" [AQR-CFP]; the TSMOM and VME files carry no cost statement, so presume them gross too. **Definition.** **Own judgement:** never compare these series to a live fund, and record the download date in any study that uses them.
4. **A long-short stock anomaly must pay the short leg's borrow.** Across 162 anomalies the average long-short return is 0.14%/month before short-sale costs and comes from the short leg; after borrow fees it is -0.01% [MPP]. A long-only or ETF version is a different strategy and is tested as one. **Moderate** (one independent source, abstract read; CV point the same way, quoting 10 to 20 bps/month borrow costs from other papers).
5. **Raise the significance bar for a new signal.** **Own judgement:** treat a single new long-short signal with net t < 3 as unproven. Anchors: published HXZ use a multiple-testing hurdle of |t| = 2.78 [HXZ]; NMV observe that far fewer anomalies clear t > 3 once costs are counted [NMV].
6. **Name the crash regime before trusting a Sharpe ratio.** Carry: global recessions (3.2). Cross-sectional momentum: panic states after market declines, high volatility, and the rebound (3.8). Trend: fast crashes such as 1987 and high-correlation markets (3.9, 3.10). Grades as in those rules. **Own judgement:** a backtest window that skips its style's crash regime is not evidence.

## 1. Definitions

| # | Rule | Grade | Source |
|---|---|---|---|
| 1.1 | Carry = the return if prices stay the same. For a futures or forward contract with spot S and futures price F, fully collateralized carry is C = (S - F) / F. Return = carry + expected price change + shock. | Definition | KMPV (WP) eq. 1, 5 |
| 1.2 | Per asset class: currency carry is the interest-rate differential; equity-index carry is expected dividend yield minus the short rate, read from futures; commodity carry is the convenience yield net of storage, read from the futures curve slope; 10-year bond carry is about yield minus short rate minus modified duration times the roll-down (y10 - y9y11m). | Definition | KMPV (WP) sections I.A to I.D, eq. 17 |
| 1.3 | Bond carry correlates 0.90 with the plain 10y minus 3m yield spread, and portfolios built on either correlate 0.91. **Own judgement:** use the yield spread when roll-down data is missing. | Weak (single tied source) | KMPV (WP) section I.D |
| 1.4 | "Current carry" has seasonal noise (dividend calendars, seasonal commodities); "carry1-12", the 12-month average of current carry, smooths it and the paper reports it as typically stronger. | Weak (single tied source) | KMPV (WP) section II.C |
| 1.5 | Momentum signal: past 12-month return skipping the latest month (MOM2-12), the same in every asset class. AMP report non-stock momentum is stronger without the skip. | Definition | AMP pp.936-937 |
| 1.6 | Value signal: stocks BE/ME; country indices the MSCI BE/ME; commodities log(average spot 4.5 to 5.5 years ago / spot today); currencies the negative 5-year real (PPP-adjusted) exchange-rate return; bonds the 5-year change in 10-year yields. | Definition | AMP p.937 |
| 1.7 | Cross-sectional weights in KMPV, AMP and MOP: rank-based, w_i = z (rank_i - (N+1)/2), scaled so longs sum to 1 and shorts to -1, rebalanced monthly. KMPV report the main results hold with equal-weighted top/bottom 20, 25 or 30% sorts. | Definition | KMPV (WP) eq. 23 |
| 1.8 | Time-series momentum (trend): long if the asset's own past excess return is positive, short if negative; size each position at 40% / ex-ante vol (MOP section 4.1, p.236), with vol from an exponentially weighted estimate with a 60-day centre of mass (section 2.4, p.233). HOP combine 1-, 3- and 12-month signals and target 10% portfolio vol using a 3-year rolling covariance. | Definition | MOP; HOP |

## 2. Costs and turnover

| # | Rule | Grade | Source |
|---|---|---|---|
| 2.1 | US stock anomalies: round-trip costs for typical value-weighted strategies average over 50 bps (low-frequency effective-spread estimates); costs cut the realized spread by at least 1% of one-sided monthly turnover (20% turnover costs at least 20 bps/month); equal-weighted versions cost 2 to 3 times more. These are working-paper numbers and likely too high after 2003 (see 2.4). | Moderate (independent, one source) | NMV (WP) p.3 |
| 2.2 | Turnover taxonomy: low (each side turns over less than once a year), mid (1 to 5 times), high (more than 5). Mid-turnover monthly strategies turn over 14% to 35% per side per month and pay 20 to 57 bps/month, often over half the gross spread. Only 2 strategies above 50% monthly turnover keep significant net spreads even with cost mitigation. | Moderate (independent; working-paper numbers, published abstract says "few") | NMV (WP) pp.15-18, abstract |
| 2.3 | The most effective simple mitigation is a buy/hold band: buy only when the signal enters the extreme S% (e.g. top 10%), hold until it leaves the wider s% (e.g. top 20%). Quarterly rebalancing and trading only low-cost names also help; for very high-turnover strategies, combining all three does better than the band alone. | Moderate (independent, one source) | NMV (WP) section 5.3, abstract |
| 2.4 | After 2003, all four low-frequency spread estimators (Hasbrouck, Corwin-Schultz, Kyle-Obizhaeva, Abdi-Ranaldo) read 25 to 50 bps too high versus intraday spreads, so NMV-style costs overstate expected costs going forward. For recent US stocks, use intraday (high-frequency) spreads. Where intraday data is missing, the average of the four tracks intraday spreads best (90% correlation with TAQ versus 85% for the best single one), but keeps the upward bias. | Moderate (independent, one source, full text) | CV pp.4, 7 (PDF pages) |
| 2.5 | Effective spread ignores price impact; it is the cost for a small liquidity taker [NMV]. AQR's proprietary-execution study (FIM) argued institutional costs are far lower than academic estimates; CV find their own cost-mitigated costs "quite similar" to FIM's once sample period and anomaly selection match, and trace FIM's higher net profits to pre-2006 data. | Moderate (CV independent, full text; FIM tied and not read) | NMV (WP) p.5; CV pp.4, 28 |
| 2.6 | Institutional futures cost reference, one-way, 2003-2016: equity index 6 bps, bonds 1 bp, commodities 10 bps, currencies 3 bps; assumed 2x for 1993-2002 and 6x before 1993; futures roll costs excluded. **Own judgement:** treat as a floor for retail ETF or futures execution. | Weak (AQR proprietary, tied, unaudited; "estimated with a significant amount of uncertainty" per the authors) | HOP Exhibit B1 |
| 2.7 | Costs and fees from the trend century: 18.0% gross, 11.0% net of simulated costs, 7.3% net of 2-and-20 fees (Sharpe 0.76 net), 1880-2016, so costs took 7.0 points (inflated by the 2x and 6x historical multipliers) and fees 3.7. For 2010-2016: 7.6%, 6.2% and 3.3% (Sharpe 0.41), so at modern costs fees (2.9 points) outweighed costs (1.4). | Moderate (tied, but the recent decay cuts against the authors' product) | HOP Exhibit 1 |
| 2.8 | **Own judgement:** in `sure/quant`, set `cost_model(commission_bps, half_spread_bps)` from live quotes per ETF, rerun at 2x and 3x the base cost, and report the cost multiple at which net Sharpe hits zero. | | 2.1 to 2.7 |

## 3. Evidence by style

| # | Rule | Grade | Source |
|---|---|---|---|
| 3.1 | Carry predicted returns in all nine asset classes studied (equities, bonds, currencies, commodities, Treasuries, credit, index calls and puts). Average within-class Sharpe 0.74 versus 0.21 for passive exposure; a vol-weighted diversified carry portfolio had Sharpe 1.10 versus 0.47 passive. All gross of costs; KMPV note carry "faces larger transaction costs" than passive. | Weak (single tied source; DHL independently confirm only that currency carry earned a positive mean) | KMPV (WP) pp.19-22 |
| 3.2 | Carry losses cluster: the three worst diversified carry drawdowns (1972-75, 1980-82, Aug 2008 to Feb 2009) coincided with global recessions, when every asset class's carry did worse than passive. Currency carry is negatively skewed; diversified multi-asset carry skew is near zero. | Moderate (tied; DHL independently find dollar-neutral G10 carry highly negatively skewed with downside risk) | KMPV (WP) pp.2-4; DHL |
| 3.3 | Dollar-neutral G10 currency carry: positive mean, strongly negative skew, correlated with risk factors, real downside risk. A diversified dollar-carry portfolio showed higher Sharpe and minimal skew. | Weak (independent, abstract plus working-paper skim) | DHL |
| 3.4 | Currency carry, momentum and value may not survive publication: replicating the published studies, average out-of-sample Sharpe fell from +0.39 to -0.32 after publication. | Contested with 3.1 for currencies going forward (independent, abstract only) | HKOS |
| 3.5 | Value and momentum premia appeared in eight markets (US, UK, Europe and Japan stocks; country indices; bonds; currencies; commodities). Value and momentum correlate about -0.60 within stock markets and -0.49 in other asset classes, so a 50/50 combination beats either alone in every market; the global 50/50 combo had gross Sharpe 1.45 using in-sample vol weights. | Moderate (tied; independent replication here covers only US stock momentum, which HXZ find significant but smaller than first reported) | AMP pp.945-950 |
| 3.6 | AMP note costs would cut the stock strategies more than the futures ones, so net of costs the non-stock strategies matter relatively more. | Weak (tied; a footnote, not measured) | AMP fn.12 |
| 3.7 | US value premium (value minus market) was much lower in the second half of July 1963 to June 2019, but monthly volatility prevents rejecting equal expected premiums in both halves. **Own judgement:** do not assume value is dead, and do not assume the full-sample mean. | Weak (abstract only; the Dimensional tie cuts against the finding) | FF21 |
| 3.8 | Momentum crashes are partly forecastable: they come in panic states after market declines with high volatility, as markets rebound. An implementable dynamic strategy using forecasts of momentum's mean and variance roughly doubles the static strategy's alpha and Sharpe. | Weak (abstract only; Moskowitz consults for AQR) | DM |
| 3.9 | Trend (TSMOM, 1-, 3-, 12-month blend, 67 markets) was positive in every decade 1880-2016; average per-market Sharpe about 0.4; it gained in 8 of the 10 worst 60/40 drawdowns (average length about 15 months) but can miss fast crashes such as 1987; its own drawdowns reached about 25%. | Moderate (tied; HLWZ independently find the strategy profitable) | HOP |
| 3.10 | Trend did worse when cross-market correlations were high (late 2008 to mid-2014, "risk-on/risk-off"): vol targeting shrinks positions and there are fewer distinct trends. Lagging the signal one month hurt, most for the 1-month signal. | Weak (single tied source) | HOP Exhibits 2, 10, 11 |
| 3.11 | Whether TSMOM is return predictability is disputed: asset-by-asset regressions show little predictability in- or out-of-sample, the pooled t-statistic fails bootstrap critical values, and a strategy built on the historical sample mean performs about as well. **Own judgement:** treat trend's edge as diversification and vol targeting until your own test separates it from a sample-mean strategy. | Contested (HLWZ independent, abstract; MOP tied, full text) | HLWZ; MOP |

## 4. Replication and publication decay (US stock anomalies)

| # | Rule | Grade | Source |
|---|---|---|---|
| 4.1 | With NYSE breakpoints and value weights, 65% of 452 anomalies fail |t| >= 1.96 and 82% fail 2.78; 96% of the trading-frictions group fail. Survivors are smaller than originally reported (price momentum included). HXZ blame microcaps, which Fama and French (2008) put at 3% of market cap but 60% of stocks. | Moderate (independent; published abstract plus working-paper introduction) | HXZ |
| 4.2 | JKP's redefined factor set (153 characteristics, 1-month holding period only, 15 factors added, 34 never-significant ones dropped, capped value weights, CAPM alpha, Bayesian multiple testing, 93 countries) replicates at 84.9%. They decompose the gap from HXZ's 35% into sample length, holding period, capped weights, the exclusions and alpha versus raw return. | Contested with 4.1 on the headline rate (JKP tied, which favours its own finding; CZ independently support reproducibility, 4.3) | JKP (WP) pp.2-7 |
| 4.3 | Using each paper's own method, 98% of 161 clearly significant predictors reproduce with t > 1.96; reproduced t-stats regress on originals with slope 0.90, R² 83%. Reproduction is not net profitability. | Weak (independent, FEDS working-paper abstract only) | CZ |
| 4.4 | The replication debate is about gross, in-sample significance. Net of costs, post-publication and post-2005, expected returns are about zero, and long-short anomaly returns vanish after borrow fees (rails 1, 4). A factor that "replicates" can still be untradeable. JKP, on gross returns, find attenuated but positive out-of-sample alpha. | Strong for the net result (CV full text, MPP independent) | CV; MPP; MP; JKP p.7 |
| 4.5 | Post-publication declines are greater for predictors with higher in-sample returns, and returns are higher in portfolios concentrated in high-idiosyncratic-risk, illiquid stocks [MP]. JKP read some attenuation as expected under Bayesian shrinkage and find higher in-sample alpha still predicts higher out-of-sample alpha. | Moderate (MP independent, abstract; JKP tied) | MP; JKP (WP) p.7 |

## 5. Data sources

| # | Rule | Grade | Source |
|---|---|---|---|
| 5.1 | AQR data library: TSMOM factors (58 instruments, from Jan 1985, 12-month signal, 1-month hold); Value and Momentum Everywhere factors (8 markets, from Jan 1972); Century of Factor Premia (value, momentum, carry, defensive in six asset classes, from 1926 in the file). Cite "AQR Capital Management, LLC." | Definition | AQR-lib; AQR-TSMOM; AQR-VME; AQR-CFP |
| 5.2 | Updated AQR series are "highly (but not perfectly) correlated" with the original paper data even over the same sample, and AQR publishes both. **Own judgement:** use the static "Original Paper Data" file to reproduce a paper, the updated file for new tests, and never mix them. | Definition | AQR-lib |
| 5.3 | AQR's own century study of value, momentum, carry and defensive found the premia out-of-sample but timing them "likely fails to overcome implementation frictions". Do not build factor timing on these series without costs. | Weak (tied; abstract as posted by AQR) | ILMT via AQR-CFP |
| 5.4 | JKP global factors (153 factors, 13 themes, 93 countries) at jkpfactors.com; the site lists Kelly and Pedersen at AQR. | Definition | JKP-site |
| 5.5 | Open Source Asset Pricing (Chen-Zimmermann) publishes predictor returns and signals; its October 2024 release fixed a look-ahead bug in AnnouncementReturn. Pin and record the release you downloaded. | Definition | OSAP-site |
| 5.6 | **Own judgement:** any study in `sure/` that pulls one of these files saves the file hash and download date next to the result, so a provider rewrite cannot silently change it. | | 5.2, 5.5 |

## 6. Checklist before claiming a carry, value, momentum, trend or anomaly edge

1. Which style and which literature definition (section 1)? Note every deviation.
2. Gross and net, turnover, break-even cost, base cost from live quotes, 2x and 3x stress (rail 2, 2.8).
3. Short leg: borrow fees and availability, or test long-only separately (rail 4).
4. Split the sample at the source's publication date and at 2005; report each (rail 1, 4.4).
5. Net t >= 3 for a new signal; count every variant tried (rail 5).
6. Crash regime inside the window, and the result in it (rail 6).
7. Tie check on every source the case rests on; find one independent source or downgrade.
8. Vintage-stamp any provider dataset (5.2, 5.6).
9. Benchmark against the simplest alternative: passive exposure for carry, a sample-mean strategy for trend (3.1, 3.11).
10. Paper only. A positive result here goes to sure's investment research protocol, never straight to a position.
