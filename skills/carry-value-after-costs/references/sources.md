# Sources for carry-value-after-costs

Read 2026-10-19 to 2026-10-22. **Depth** is what was actually read: "full text" means the whole article or working paper was extracted and the cited sections read; "partial" means only the named sections; "abstract" means the OpenAlex, Semantic Scholar or publisher abstract only, so a rule citing it is limited to what the abstract states. Where the working paper was read but the published version was not reachable (publisher blocked automated access), the published abstract was compared with the working paper and numbers from the published abstract win; rules that use working-paper numbers say "(WP)". **Ties** records industry affiliation as stated in the source or the provider's own page; "not read" means no conflict statement was read, not that none exists.

Tiers: **1** = primary data documentation from the provider. **2** = papers. Tier 3 repositories and tier 4 practitioner write-ups were not cited.

## Tier 1: data documentation

| Key | Source | URL | Depth | Settles |
|---|---|---|---|---|
| AQR-lib | AQR, "About the AQR Data Library" (2017) | https://www.aqr.com/Insights/Datasets/About-the-AQR-Data-Library | full page | rail 3; 5.2 (hypothetical portfolios, not live; original vs updated files; full history rewritten on update; citation line) |
| AQR-TSMOM | AQR, "Time Series Momentum: Factors, Monthly" page and xlsx (updated 2026-05-29) | https://www.aqr.com/Insights/Datasets/Time-Series-Momentum-Factors-Monthly | page plus workbook header | rail 3; 5.1 (58 instruments, from Jan 1985, 12-month signal, 1-month hold; "AQR reconstructs the full history each time"; no cost statement found) |
| AQR-VME | AQR, "Value and Momentum Everywhere: Factors, Monthly" page and xlsx (updated 2026-07-31) | https://www.aqr.com/Insights/Datasets/Value-and-Momentum-Everywhere-Factors-Monthly | page plus workbook header | 5.1 (8 markets, from Jan 1972; no cost statement found) |
| AQR-CFP | AQR, "How Do Factor Premia Vary Over Time? A Century of Evidence, Factor Data Monthly" page and xlsx (updated 2026-02-27) | https://www.aqr.com/Insights/Datasets/Century-of-Factor-Premia-Monthly | page plus workbook Definition sheet | rail 3 ("returns are presented gross of trading costs and fees"); 5.1; 5.3 |
| JKP-site | Global Factor Data (jkpfactors.com), home page | https://jkpfactors.com/ | full page | 5.4 (153 factors, 13 themes, 93 countries; authors listed at AQR; data through Dec 2025) |
| OSAP-site | Open Source Asset Pricing, home page | https://www.openassetpricing.com/ | full page | 5.5 (2024-10-14 release fixed a look-ahead bug in AnnouncementReturn) |

## Tier 2: papers

| Key | DOI | Source | Depth | Ties | Settles |
|---|---|---|---|---|---|
| KMPV | 10.1016/j.jfineco.2017.11.002 | Koijen, Moskowitz, Pedersen, Vrugt 2018, "Carry", JFE 127(2):197-225 | full text of NBER WP w19325 (10.3386/w19325, Aug 2013); published version and abstract not reachable | WP: "Moskowitz and Pedersen are affiliated with AQR Capital Management"; NBER disclosure flag | 1.1 to 1.4, 1.7; 3.1, 3.2; rail 6 |
| AMP | 10.1111/jofi.12021 | Asness, Moskowitz, Pedersen 2013, "Value and Momentum Everywhere", JF 68(3):929-985 | full text, published version (author-hosted copy) | Asness at AQR; Moskowitz consultant to AQR; Pedersen at AQR (title footnote) | 1.5, 1.6; 3.5, 3.6 |
| MOP | 10.1016/j.jfineco.2011.11.003 | Moskowitz, Ooi, Pedersen 2012, "Time Series Momentum", JFE 104(2):228-250 | full text, published version (author-hosted copy), sections 2.4 and 4.1 | Ooi and Pedersen listed at AQR | 1.8; 3.11; lead-skill attribution fix |
| HOP | 10.3905/jpm.2017.44.1.015 (SSRN 10.2139/ssrn.2993026) | Hurst, Ooi, Pedersen 2017, "A Century of Evidence on Trend-Following Investing", JPM 44(1):15-29 | full text, published version (AQR-hosted PDF), Exhibits 1 and B1 read from rendered pages | each author "is a principal at AQR Capital Management" (p.2); AQR disclaimer | 1.8; 2.6, 2.7; 3.9, 3.10; rail 6 |
| NMV | 10.1093/rfs/hhv063 | Novy-Marx, Velikov 2016, "A Taxonomy of Anomalies and Their Trading Costs", RFS 29(1):104-147 | full text of NBER WP w20721 (10.3386/w20721, Dec 2014) plus published abstract | none stated in what was read (Rochester; Richmond Fed) | rails 2, 5; 2.1 to 2.3, 2.5 |
| HXZ | 10.1093/rfs/hhy131 | Hou, Xue, Zhang 2020, "Replicating Anomalies", RFS 33(5):2019-2133 | published abstract; NBER WP w23394 (10.3386/w23394) introduction only (partial; WP counts differ: 447 anomalies, 64%, 85% at t=3). The 3% / 60% microcap figure is Fama and French (2008) as quoted by HXZ | not read | rail 5; 4.1, 4.4 |
| JKP | 10.1111/jofi.13249 | Jensen, Kelly, Pedersen 2023, "Is There a Replication Crisis in Finance?", JF 78(5):2465-2518 | NBER WP w28432 (10.3386/w28432, Feb 2021) pp.1-9 (partial) plus published abstract (same four conclusions) | WP: AQR "may or may not apply similar investment techniques"; NBER disclosure flag; jkpfactors.com lists Kelly and Pedersen at AQR | 4.2, 4.4, 4.5 |
| MP | 10.1111/jofi.12365 | McLean, Pontiff 2016, "Does Academic Research Destroy Stock Return Predictability?", JF 71(1):5-32 | abstract | not read | rail 1; 4.4, 4.5 |
| CV | 10.1017/s0022109022000874 | Chen, Velikov 2023, "Zeroing In on the Expected Returns of Anomalies", JFQA 58(3):968-1004 | full text, published open-access version; cited PDF pages 2-4, 7, 28 | none stated (Federal Reserve Board; Penn State) | rails 1, 4; 2.4, 2.5; 4.4 |
| MPP | 10.1111/jofi.13501 | Muravyev, Pearson, Pollet 2025, "Anomalies and Their Short-Sale Costs", JF 80(6):3639-3694 | abstract | not read | rail 4; 4.4 |
| CZ | 10.1561/104.00000112 | Chen, Zimmermann 2022, "Open Source Cross-Sectional Asset Pricing", CFR 11(2):207-264 | FEDS working-paper abstract only (FEDS 2021-037, 10.17016/FEDS.2021.037, Fed page); CFR version not read | none stated | 4.3 |
| HLWZ | 10.1016/j.jfineco.2019.08.004 | Huang, Li, Wang, Zhou 2020, "Time Series Momentum: Is It There?", JFE 135(3):774-794 | abstract (Semantic Scholar) | not read | 3.9, 3.11 |
| DM | 10.1016/j.jfineco.2015.12.002 | Daniel, Moskowitz 2016, "Momentum Crashes", JFE 122(2):221-247 | abstract | Moskowitz consults for AQR (per AMP 2013) | rail 6; 3.8 |
| DHL | 10.1561/104.00000051 | Daniel, Hodrick, Lu 2017, "The Carry Trade: Risks and Drawdowns", CFR 6(2):211-262 | abstract plus NBER WP w20433 skim (partial) | not read | 3.1, 3.2, 3.3 |
| HKOS | 10.1016/j.irfa.2022.102245 | Hutchinson, Kyziropoulos, O'Brien, O'Reilly, Sharma 2022, "Are carry, momentum and value still there in currencies?", IRFA 83:102245 | abstract | not read | 3.4 |
| FF21 | 10.1093/rapstu/raaa021 | Fama, French 2021, "The Value Premium", RAPS 11(1):105-121 | abstract | authors tied to Dimensional Fund Advisors (general knowledge, not read in the paper); finding cuts against value | 3.7 |
| ILMT | no DOI found; https://www.aqr.com/Insights/Datasets/Century-of-Factor-Premia-Monthly | Ilmanen, Israel, Lee, Moskowitz, Thapar 2021, "How Do Factor Premia Vary Over Time? A Century of Evidence" | abstract as posted on AQR-CFP | AQR | 5.3 |
| FIM | 10.2139/ssrn.2294498 | Frazzini, Israel, Moskowitz 2012, "Trading Costs of Asset Pricing Anomalies" (SSRN; AQR proprietary execution data) | not read; known only through NMV p.2 and CV pp.4, 28 | AQR | 2.5 (the side CV reconcile) |

## Paper search log

OpenAlex `api.openalex.org/works?search=`, 2026-10-19 (result counts as returned):
- `carry Koijen Moskowitz Pedersen Vrugt` (144): KMPV, its NBER WP, Jurek 2014 crash-neutral carry (not used), Accominotti et al. 2019 currency regimes (not used), HKOS
- `value and momentum everywhere` (95,808): AMP, SSRN versions, Gupta-Kelly factor momentum (not used)
- `century of evidence on trend-following investing` (410,680): HOP, crypto and crisis trend papers (not used)
- `taxonomy of anomalies and their trading costs` (18,422): NMV, NBER WP, Zaremba-Nikorowski emerging Europe (not used)
- `replicating anomalies Hou Xue Zhang` (4,063): HXZ WP
- `is there a replication crisis in finance` (136,239): JKP, NBER WP, SSRN versions
- `zeroing in on the expected returns of anomalies` (60,143): CV, FEDS version
- `trading costs Frazzini Israel Moskowitz` (382) and `Frazzini Israel Moskowitz trading costs of asset pricing anomalies` (301): FIM not indexed (its SSRN DOI was later found through Crossref); found MPP and Goyal-Jegadeesh-Wu 2026 auction price impact (not used)
- `time series momentum is it there` (713,171): MOP, HLWZ, He-Li 2015 (not used), Kim-Tse-Wald 2016 (not read, not used)
- `does academic research destroy stock return predictability` (17,841): MP
- `momentum crashes Daniel Moskowitz` (727): resolved DM by DOI
- `size value and momentum in international stock returns` (41,489): Fama-French 2012; abstract unavailable from OpenAlex, Semantic Scholar (publisher-elided), Crossref and SSRN (blocked), so it is **not cited**
- `Fama French the value premium` (20,989): resolved FF21 by DOI
- `carry trades and currency crashes` (5,357): Brunnermeier-Nagel-Pedersen 2008 (not used: Pedersen tied, DHL covers the point independently)
- `the carry trade risks and drawdowns` (9,811): DHL
- `open source cross-sectional asset pricing Chen Zimmermann` (803) and `Open Source Cross-Sectional Asset Pricing`: CZ, FEDS version
- `How do factor premia vary over time a century of evidence` and an author-name variant: ILMT not indexed; used AQR's posted abstract

Read versus cited: opened 6 full texts (KMPV WP, AMP, MOP, HOP, NMV WP, CV), 3 partial reads (JKP WP pp.1-9, HXZ introduction, DHL skim), 6 provider pages and 7 abstract-only papers (MP, MPP, CZ, HLWZ, DM, HKOS, FF21). Cited: those 16 papers, ILMT through AQR's posted abstract, and FIM only through secondary quotes. Found but not cited: Fama-French 2012 (abstract unobtainable), Brunnermeier-Nagel-Pedersen 2008, Kim-Tse-Wald 2016, Jurek 2014, Accominotti et al. 2019, Gupta-Kelly 2019, Zaremba-Nikorowski 2019, Goyal-Jegadeesh-Wu 2026, He-Li 2015.

## Prescreen, 2026-10-20

`screen-papers.py` works on PubMed IDs and none of these finance papers is in PubMed, so the screen ran by DOI instead: OpenAlex `is_retracted` plus Crossref notices that update each DOI (`api.crossref.org/works?filter=updates:<doi>`) and each record's own `update-to` and `relation` fields. All 21 DOIs checked (the 16 published papers above, HOP via its SSRN DOI, plus NBER w19325, w20721, w23394, w28432 and FEDS 2021-037): 0 retracted, 0 correction or concern notices, 0 relations. HOP's JPM DOI resolved in Crossref with no update notice; FIM's SSRN DOI resolved 2026-10-22 and was not screened further because no rule rests on it alone. Crossref coverage of finance-journal corrections is incomplete, so "no notice" means none registered, not certified clean.

Funding and conflicts were not machine-screened (no PubMed route). Ties were read from the papers' own affiliation lines, footnotes and acknowledgments where full text was read, and from provider pages otherwise (column above).

## Independent review

See `review-2026-10-22.md` for the fresh-lens verification and what changed.
