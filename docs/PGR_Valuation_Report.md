# Progressive Corporation (PGR): Insurance Company Valuation Report

*Valuation date: December 4, 2026. Educational project built from public filings. Not investment advice.*

## Summary

**Conclusion.** Under base-case assumptions, Progressive's shares are worth about **$228** (probability-weighted), almost exactly the **$229.16** market price. The market is pricing in roughly what this model assumes: strong profitability that fades gradually as auto insurance pricing becomes more competitive.

| Scenario | Probability | Value per share (residual income) | Versus price | Dividend discount cross-check |
|---|---|---|---|---|
| Bear | 25% | $147.73 | -35.5% | $128.06 |
| Base | 50% | $227.55 | -0.7% | $203.46 |
| Bull | 25% | $308.66 | +34.7% | $262.33 |
| **Probability-weighted** | | **$227.87** | **-0.6%** | $199.33 |

**Three things drive the answer:**
1. **Cost of equity** (the return investors require). At 7% the base value is $315 per share; at 10% it is $178.
2. **Long-run return on equity** (net income divided by shareholders' equity). The base case fades to 18% from a recent 33%; each 2 percentage points is worth about $24 per share.
3. **Loss ratio** (claims cost divided by premiums earned). The base case drifts from 68% to 70% from the last twelve months' 67.1%.

**Key caveats.** The peer comparison is weak (R-squared 0.02 across six companies) and points below the price. The cost of equity uses a judgment floor of 8.5% because the standard formula gives an unrealistically low 7.2%. The dividend discount model is deliberately conservative. Details are in the limitations section.

![Football field](../images/football_field.png)

---

## 1. Company snapshot

Progressive is one of the largest U.S. auto insurers. Key facts from the SEC filings (dollars in millions unless noted):

| | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | Last twelve months to Sep 2026 |
|---|---|---|---|---|---|---|
| Net premiums earned | 44,369 | 49,241 | 58,664 | 70,799 | 81,661 | 85,503 |
| Net income | 3,351 | 722 | 3,902 | 8,480 | 11,308 | 11,622 |
| Approximate combined ratio | 96.9% | 97.3% | 96.4% | 90.3% | 88.9% | 89.0% |
| Return on equity | n/a | 4.2% | 21.6% | 37.0% | 40.5% | 33.2% |
| Book value per share | $30.35 | $26.32 | $33.80 | $43.67 | $51.75 | $59.56 |

The combined ratio is losses plus expenses divided by premiums; below 100% means the company makes an underwriting profit. Progressive moved from near break-even (about 97%) to a very profitable 89% in two years. The central valuation question is how much of that profitability lasts.

## 2. Method

**Residual income model (primary).** Value per share starts from book value and adds the present value of all future "residual income", which is the profit earned above what shareholders require.

- Residual income = net income - (cost of equity x beginning book value)
- Value = book value today + present value of residual income in years 1 to 5 + present value of a terminal value
- Terminal value = (long-run return on equity - cost of equity) x year-5 book value / (cost of equity - growth rate)

This model suits an insurer because book value is a meaningful measure of its capital, and it relies less on distant cash flows than a standard discounted cash flow.

**Cost of equity.** Risk-free rate 4.84% (10-year Treasury) plus adjusted beta times a 5% equity risk premium. Raw beta is 0.21; the Blume adjustment (0.67 x raw + 0.33) gives 0.47 and a formula result of 7.2%. A beta that low for an insurer reflects a thin sample, so the model uses a **floor of 8.5%**. This is a judgment call and is highlighted in yellow on the Inputs sheet.

**Projection mechanics.** Year 0 is the September 30, 2026 balance sheet. Each year: net premiums earned grow; underwriting income = premiums x (1 - loss ratio - expense ratio); investment income = yield x beginning investments; plus net fee income, less interest on $8.4 billion of debt, less 21% tax. Dividends (60% of net income) reduce book value. The investment portfolio grows with the float (policyholder money held in reserves and unearned premiums) and retained earnings.

## 3. Scenarios

| Assumption | Bear | Base | Bull |
|---|---|---|---|
| Premium growth, years 1 to 5 | 4.0%, then 2.5% | 5.5% falling to 4.0% | 7.0% falling to 5.0% |
| Loss ratio, year 1 to year 5 | 70% to 73.5% | 68% to 70% | 67% to 68% |
| Expense ratio | 22.5% | 21.8% | 21.0% |
| Investment yield | 3.7% | 4.0% | 4.2% |
| Long-run return on equity | 14% | 18% | 22% |

Base case results: net income of $11.1 billion in year 1 rising to $12.2 billion in year 5; return on equity falls from 32% to 23% as the equity base grows; book value reaches $57.4 billion by 2031.

## 4. Reserve adequacy

Insurers set aside reserves for claims not yet paid. Using the FY2025 filing's reserve note:

- **Roll-forward.** Net reserves rose from $24.8 billion (start of 2023) to $39.5 billion (end of 2025). The model reproduces the reported ending balances exactly.
- **Prior-year development.** Reserves for older accident years were adverse by 4.4% of beginning reserves in 2023, then favorable by 1.4% in 2024 and 4.0% in 2025, meaning earlier estimates turned out too high recently.
- **Chain-ladder test.** A paid chain-ladder on the Personal Lines vehicle direct-liability triangle (accident years 2021 to 2025, tail factor 1.010) indicates the carried unpaid claims are about 8% redundant (about $1.07 billion on this line).
- **Valuation treatment.** Only 25% credibility is given to that single-line indication, producing a $648 million after-tax addition to equity (about $1.12 per share).

## 5. Cross-checks

**Dividend discount model.** Discounts projected dividends and a terminal dividend growing at 3%. It gives $203 in the base case, about 11% below the residual income value. This is by design: a 60% payout leaves retained capital that the simple terminal dividend does not credit.

**Peer price-to-book regression.** Six peers (Allstate, Travelers, Chubb, W. R. Berkley, Hartford, Cincinnati Financial) were regressed on return on equity. R-squared is 0.02, so the fit is essentially noise. Peer price-to-book interquartile range implies $116 to $161 per share. Progressive trades at 3.85 times book versus a peer median of 2.08, because it earns a higher return and has grown faster. This is a reference range, not a target.

## 6. Sensitivity

![Sensitivity](../images/sensitivity.png)

Base-case value per share across cost of equity (rows) and long-run return on equity (columns):

| Cost of equity | 14% | 16% | 18% | 20% | 22% |
|---|---|---|---|---|---|
| 7.0% | $244 | $279 | $315 | $350 | $385 |
| 8.0% | $197 | $224 | $251 | $278 | $305 |
| **8.5%** | $180 | $204 | **$228** | $252 | $275 |
| 9.0% | $165 | $187 | $208 | $230 | $251 |
| 10.0% | $143 | $160 | $178 | $195 | $213 |

The full workbook also has a second table varying growth between 2% and 4%.

## 7. Integrity checks

The Checks sheet runs 17 automatic tests, all passing at delivery: balance sheets balance; computed revenue and net income equal reported figures; book value per share, trailing return on equity and EPS tie to Yahoo Finance; the reserve roll-forward ties to reported balances; book value roll-forward identities hold in all scenarios; the sensitivity table ties to the valuation; probabilities sum to 100%; cost of equity exceeds growth; scenarios are ordered bear < base < bull; and no formula errors exist.

## 8. Limitations

- **Cost of equity floor** is a judgment, and the answer is very sensitive to it.
- **Peer regression** has six data points and almost no explanatory power.
- **Dividend model** is conservative by construction.
- **Reserve adjustment** rests on one line of business and five years of data; credibility is set at 25%.
- **Timing.** Projections start from the September 30, 2026 balance sheet; the price is from December 4, 2026 and the model does not roll forward one quarter.
- **Simplifications.** No realized investment gains are forecast; unrealized losses in equity (about $2.7 billion) are left in book value; fiscal years are annual from October.
- **Data sources.** SEC filings (10-K for FY2021 to FY2025 and the September 2026 10-Q), Yahoo Finance for market data, and FRED for the 10-year Treasury yield.

## 9. How to use the workbook

Open `model/PGR_Valuation.xlsx`. Change blue cells on the Inputs sheet (yellow highlights mark key judgments); everything else recalculates. Sheet order: Cover, Sources, Inputs, Hist, Proj, Reserves, Valuation, Comps, Sensitivity, Summary, Checks. Colour code: blue = typed input, black = formula, green = link from another sheet.

The workbook was generated with `scripts/build_workbook.py` (Python with openpyxl) from the JSON files in `data/`, then recalculated and verified. The finished model is a standard Excel file with live formulas.
