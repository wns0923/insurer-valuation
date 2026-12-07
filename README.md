# Insurer Valuation: Progressive (PGR)

An Excel valuation of Progressive Corporation using a residual income model, with scenarios, a reserve adequacy test, a dividend discount cross-check, a peer comparison and sensitivity tables.

## Summary

- **Result:** probability-weighted value of about **$228 per share** versus a **$229.16** price on Dec 4, 2026 (-0.6%). Bear $148, base $228, bull $309.
- **Method:** book value plus the present value of profit above the cost of equity (residual income), over five projected years plus a terminal value.
- **What drives it:** cost of equity (value ranges $178 to $315 across 7% to 10%), long-run return on equity, and the loss ratio.
- **Checks:** 17 automated integrity checks in the workbook, all passing; book value per share, return on equity and EPS tie to Yahoo Finance.
- **Caveats:** the peer regression is weak (R-squared 0.02, six peers); the cost of equity uses an 8.5% judgment floor; the dividend model is conservative.

![Football field](images/football_field.png)

## Contents

| Path | What it is |
|---|---|
| `model/PGR_Valuation.xlsx` | The 11-sheet Excel model (change blue cells on Inputs) |
| `docs/PGR_Valuation_Report.md` | Full written report |
| `docs/PGR_Model_Walkthrough.md` | Sheet-by-sheet explanation |
| `data/sec/` | Financial data extracted from Progressive's SEC filings (JSON) |
| `data/market/` | Share price and peer data from Yahoo Finance and FRED (JSON) |
| `scripts/build_workbook.py` | Script that builds the workbook from the data files |
| `images/` | Charts used in the report |

Educational project built from public filings. Not investment advice.
