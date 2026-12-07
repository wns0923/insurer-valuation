# Progressive (PGR) valuation model: walkthrough

Use this to explain the model in an interview. Every number below comes from the workbook `PGR_Valuation.xlsx`.

## What it does in one sentence
Values Progressive's equity with a residual income model (book value plus the present value of earnings above the cost of equity), cross-checks with a dividend discount model and peer price-to-book, and stress-tests the answer with scenarios and sensitivity tables.

## Sheet by sheet
- **Hist**: FY2021 to FY2025 income statements and balance sheets plus the Sep-2026 quarter, typed from SEC filings. Computes loss ratio, expense ratio, approximate combined ratio, book value per share and ROE. Ties to Yahoo Finance (book value per share $59.56, ROE 33.24%, EPS $19.85).
- **Inputs**: every assumption in one place. Cost of equity = risk-free 4.84% + adjusted beta x 5% equity risk premium. Raw beta is 0.21, so CAPM gives 7.2%; I floor it at 8.5% because a beta that low is a thin-sample artifact for an insurer.
- **Proj**: Bear, Base and Bull five-year projections. Net income = underwriting income + investment income + net fees - interest, less tax. Dividends reduce book value and the investment portfolio, so payout feeds back into earnings.
- **Reserves**: reserve roll-forward (prior-year development was +4.4% adverse in 2023, then 1.4% and 4.0% favorable in 2024 and 2025) and a paid chain-ladder on the Personal Lines direct liability triangle. It indicates the carried reserves are about 8% redundant on that line; a 25% credibility weight turns that into a $648M after-tax adjustment (about $1.12 per share).
- **Valuation**: residual income model and dividend discount model for each scenario.
- **Comps**: six peers (ALL, TRV, CB, WRB, HIG, CINF), price-to-book versus ROE regression.
- **Sensitivity**: value per share across cost of equity, terminal ROE and growth. Built with live formulas, not Excel Data Tables.
- **Summary** and **Checks**: results, football field chart, and 17 integrity checks.

## The formula
Value = Book value + sum of PV(residual income, years 1 to 5) + PV(terminal value)
Residual income = Net income - cost of equity x beginning book value
Terminal value = (long-run ROE - cost of equity) x Year-5 book value / (cost of equity - g)

## Results (inputs as delivered)
| Scenario | Value per share (residual income) | Dividend model |
|---|---|---|
| Bear | $147.73 | $128.06 |
| Base | $227.55 | $203.46 |
| Bull | $308.66 | $262.33 |
| Probability-weighted (25/50/25) | $227.87 | $199.33 |

Price was $229.16 on Dec 4 2026. The model says the stock is roughly fairly valued under base assumptions. I did not adjust any input to reach that; it is sensitive to the assumptions below.

## What drives the answer (be ready to say this)
1. **Cost of equity.** At 7% the base value is $315; at 10% it is $178 (Sensitivity table 1).
2. **Long-run ROE.** Base uses 18%, below Progressive's recent 21% to 40%. Each 2 points is worth about $24 per share.
3. **Loss ratio.** Base drifts from 68% to 70% as pricing competes; the last twelve months were 67.1%.

## Honest limits
- Peer regression has an R-squared of 0.02 with six peers. It is a reference range, not a driver. Peer-based values ($116 to $161) sit well below the price because Progressive earns a higher return and has grown faster than every peer.
- The dividend model grows the Year-5 dividend at g, which ignores retained capital, so it runs about 10% to 15% below the residual income value by design.
- The reserve adjustment rests on one line of business and five diagonals. It is a small, low-weight adjustment.
- Valuation is as of the 9/30/2026 balance sheet, with prices from Dec 4 2026. Years run October to September.
- There is no VBA in this workbook. The scenario table recalculates all three cases at once, so no macro is needed. Do not list VBA for this project unless you add one yourself.
