# Run from the repository root: python scripts/build_workbook.py (needs openpyxl)
import json, datetime
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import BarChart, Reference, Series
from openpyxl.chart.shapes import GraphicalProperties
from openpyxl.formatting.rule import ColorScaleRule
from openpyxl.worksheet.properties import PageSetupProperties

H = json.load(open('data/sec/pgr_hist.json'))
R = json.load(open('data/sec/pgr_reserves.json'))
Q = json.load(open('data/sec/pgr_q3_2026.json'))
M = json.load(open('data/market/pgr_market.json'))

FONT = 'Arial'
BLUE, BLACK, GREEN, WHITE = '0000FF', '000000', '007A33', 'FFFFFF'
NAVY, LGREY, LYELLOW, LBLUE = '1F3864', 'F2F2F2', 'FFF2CC', 'DDEBF7'
thin = Side(style='thin', color='BFBFBF')

F_M = '#,##0;(#,##0);"-"'
F_M1 = '#,##0.0;(#,##0.0);"-"'
F_P = '0.0%;(0.0%);"-"'
F_P2 = '0.00%'
F_PS = '$#,##0.00'
F_X = '0.00"x"'
F_N2 = '0.00'


def put(ws, ref, v, fmt=None, bold=False, color=None, fill=None, italic=False,
        wrap=False, align=None, size=10):
    c = ws[ref]
    c.value = v
    if color is None:
        if isinstance(v, str) and v.startswith('='):
            color = GREEN if '!' in v else BLACK
        elif isinstance(v, (int, float, datetime.date)) and not isinstance(v, bool):
            color = BLUE
        else:
            color = BLACK
    c.font = Font(name=FONT, size=size, bold=bold, italic=italic, color=color)
    if fmt:
        c.number_format = fmt
    if fill:
        c.fill = PatternFill('solid', start_color=fill)
    if wrap or align:
        c.alignment = Alignment(wrap_text=wrap, horizontal=align, vertical='top' if wrap else None)
    return c


def header(ws, row, labels, start_col=1, fill=NAVY):
    for i, t in enumerate(labels):
        col = chr(ord('A') + start_col - 1 + i)
        put(ws, f'{col}{row}', t, bold=True, color=WHITE, fill=fill, align='center' if i else 'left')


def section(ws, row, text, width=9):
    for i in range(width):
        col = chr(ord('A') + i)
        ws[f'{col}{row}'].fill = PatternFill('solid', start_color=LBLUE)
    put(ws, f'A{row}', text, bold=True, fill=LBLUE)


def widths(ws, d):
    for k, v in d.items():
        ws.column_dimensions[k].width = v


wb = Workbook()
cover = wb.active
cover.title = 'Cover'
src = wb.create_sheet('Sources')
inp = wb.create_sheet('Inputs')
hist = wb.create_sheet('Hist')
proj = wb.create_sheet('Proj')
res = wb.create_sheet('Reserves')
val = wb.create_sheet('Valuation')
comps = wb.create_sheet('Comps')
sens = wb.create_sheet('Sensitivity')
summ = wb.create_sheet('Summary')
chk = wb.create_sheet('Checks')
for ws in wb.worksheets:
    ws.sheet_view.showGridLines = False
    ws.sheet_properties.pageSetUpPr = PageSetupProperties(fitToPage=True)
    ws.page_setup.orientation = 'landscape'
    ws.page_setup.fitToHeight = 0

# =============================== HIST ==================================
ws = hist
put(ws, 'A1', 'Progressive Corporation (PGR) - Historical financials', bold=True, size=14)
put(ws, 'A2', '$ millions except per share. Source: SEC XBRL financial data (10-K FY2021-FY2025, 10-Q Sep-2026). '
    'Blue = typed from filings; black = formula.', italic=True)
header(ws, 4, ['Income statement', 'FY2021', 'FY2022', 'FY2023', 'FY2024', 'FY2025', '9M 2025', '9M 2026', 'LTM Sep-26'])
years = ['2021', '2022', '2023', '2024', '2025']
cols = ['B', 'C', 'D', 'E', 'F']
rows_is = [
    (6, 'Net premiums earned', 'nep'), (7, 'Investment income', 'inv_income'),
    (8, 'Net realized gains (losses) on securities', 'realized'), (9, 'Fees and other revenues', 'fees'),
    (10, 'Service revenues', 'service_rev'),
    (12, 'Losses and loss adjustment expenses', 'lae'), (13, 'Policy acquisition costs', 'pac'),
    (14, 'Other underwriting expenses', 'other_uw'), (15, 'Policyholder credit expense', 'policyholder_credit'),
    (16, 'Investment expenses', 'inv_exp'), (17, 'Service expenses', 'service_exp'),
    (18, 'Interest expense', 'interest'), (19, 'Goodwill impairment', 'goodwill_imp'),
    (22, 'Provision for income taxes', 'tax'),
]
section(ws, 5, 'Income statement ($M)')
for r, label, key in rows_is:
    put(ws, f'A{r}', label)
    for y, c in zip(years, cols):
        put(ws, f'{c}{r}', H['income'][y].get(key, 0), F_M1)
    put(ws, f'G{r}', Q['income_9m_2025'].get(key, 0), F_M1)
    put(ws, f'H{r}', Q['income_9m_2026'].get(key, 0), F_M1)
    put(ws, f'I{r}', f'=F{r}+H{r}-G{r}', F_M1)
labels_calc = {11: 'Total revenues', 20: 'Total expenses', 21: 'Income before income taxes', 23: 'Net income'}
for r, t in labels_calc.items():
    put(ws, f'A{r}', t, bold=True)
for c in cols + ['G', 'H', 'I']:
    put(ws, f'{c}11', f'=SUM({c}6:{c}10)', F_M1, bold=True)
    put(ws, f'{c}20', f'=SUM({c}12:{c}19)', F_M1, bold=True)
    put(ws, f'{c}21', f'={c}11-{c}20', F_M1, bold=True)
    put(ws, f'{c}23', f'={c}21-{c}22', F_M1, bold=True)
put(ws, 'A24', 'Net income as reported (check)')
put(ws, 'A25', 'Total revenues as reported (check)')
put(ws, 'A26', 'Diluted EPS as reported ($)')
put(ws, 'A27', 'Diluted average shares (M)')
for y, c in zip(years, cols):
    put(ws, f'{c}24', H['income'][y]['net_income'], F_M1)
    put(ws, f'{c}25', H['income'][y]['total_rev'], F_M1)
    put(ws, f'{c}26', H['income'][y]['eps_diluted'], F_N2)
    put(ws, f'{c}27', H['income'][y]['avg_shares_diluted'], F_M1)
put(ws, 'G24', Q['income_9m_2025']['net_income'], F_M1); put(ws, 'H24', Q['income_9m_2026']['net_income'], F_M1)
put(ws, 'G25', Q['income_9m_2025']['total_rev'], F_M1); put(ws, 'H25', Q['income_9m_2026']['total_rev'], F_M1)
put(ws, 'G26', 14.21, F_N2); put(ws, 'H26', Q['income_9m_2026']['eps_diluted'], F_N2)
put(ws, 'I24', '=F24+H24-G24', F_M1); put(ws, 'I26', '=F26+H26-G26', F_N2)
put(ws, 'H27', Q['income_9m_2026']['avg_shares_diluted'], F_M1)

section(ws, 29, 'Underwriting ratios and margins')
ratio_rows = [
    (30, 'Loss & LAE ratio (losses / NEP)', '={c}12/{c}6', F_P),
    (31, 'Expense ratio ((acquisition + other UW + policyholder credit) / NEP)', '=({c}13+{c}14+{c}15)/{c}6', F_P),
    (32, 'Approx. combined ratio (excludes fee income offsets)', '={c}30+{c}31', F_P),
    (33, 'Underwriting income ($M)', '={c}6-{c}12-{c}13-{c}14-{c}15', F_M),
    (35, 'Effective tax rate', '={c}22/{c}21', F_P),
    (36, 'Net margin (NI / total revenues)', '={c}23/{c}11', F_P),
    (37, 'Net fee & service margin ((fees+service rev-service exp-inv exp) / NEP)', '=({c}9+{c}10-{c}17-{c}16)/{c}6', F_P2),
]
for r, label, f, fmt in ratio_rows:
    put(ws, f'A{r}', label)
    for c in cols + ['G', 'H', 'I']:
        put(ws, f'{c}{r}', f.format(c=c), fmt)
put(ws, 'A34', 'Net premiums earned growth')
for prev, c in zip(cols[:-1], cols[1:]):
    put(ws, f'{c}34', f'={c}6/{prev}6-1', F_P)
put(ws, 'H34', '=H6/G6-1', F_P)

header(ws, 41, ['Balance sheet ($M)', 'Dec-21', 'Dec-22', 'Dec-23', 'Dec-24', 'Dec-25', 'Sep-26'])
section(ws, 40, 'Balance sheet')
bs_rows = [
    (42, 'Total investments', 'investments'), (43, 'Total assets', 'total_assets'),
    (44, 'Unearned premiums', 'unearned_prem'), (45, 'Loss and LAE reserves (gross)', 'loss_reserves'),
    (46, 'Dividends payable on common shares', 'div_payable'), (47, 'Debt', 'debt'),
    (48, 'Total liabilities', 'total_liab'), (49, 'Series B preferred shares', 'preferred'),
    (50, "Total shareholders' equity", 'total_equity'),
]
for r, label, key in bs_rows:
    put(ws, f'A{r}', label, bold=(r in (43, 48, 50)))
    for y, c in zip(years, cols):
        put(ws, f'{c}{r}', H['balance'][y][key], F_M1)
    put(ws, f'G{r}', Q['balance_2026_09_30'].get({'investments': 'investments', 'total_assets': 'total_assets',
        'unearned_prem': 'unearned_prem', 'loss_reserves': 'loss_reserves', 'div_payable': 'div_payable',
        'debt': 'debt', 'total_liab': 'total_liab', 'preferred': 'preferred', 'total_equity': 'total_equity'}[key], 0), F_M1)
put(ws, 'A51', 'Common equity (equity less preferred)')
put(ws, 'A52', 'Common shares outstanding (M)')
put(ws, 'A53', 'Book value per common share ($)', bold=True)
put(ws, 'A54', 'Return on equity (NI / average total equity)', bold=True)
put(ws, 'A55', 'Total equity at 9/30/2025 (for LTM average)')
put(ws, 'A56', 'Balance check: assets - liabilities - equity (should be 0)')
for c in cols + ['G']:
    put(ws, f'{c}51', f'={c}50-{c}49', F_M1)
    put(ws, f'{c}53', f'={c}51/{c}52', F_PS, bold=True)
    put(ws, f'{c}56', f'={c}43-{c}48-{c}50', F_M1)
for y, c in zip(years, cols):
    put(ws, f'{c}52', H['common_shares_outstanding_m'][y], F_M1)
put(ws, 'G52', Q['balance_2026_09_30']['shares_outstanding_m'], F_M1)
put(ws, 'B54', 'n/a', align='right')
for prev, c in zip(cols[:-1], cols[1:]):
    put(ws, f'{c}54', f'={c}23/AVERAGE({prev}50,{c}50)', F_P, bold=True)
put(ws, 'G54', '=I23/AVERAGE(G55,G50)', F_P, bold=True)
put(ws, 'G55', Q['equity_2025_09_30'], F_M1)
put(ws, 'A58', 'Notes: (1) 2025 income statement adds a $1,224M policyholder credit expense. (2) $493.9M Series B preferred was '
    'redeemed in Feb 2024. (3) Dec-25 liabilities include $7,972M dividends payable. (4) LTM = FY2025 + 9M 2026 - 9M 2025; '
    'LTM ROE uses the average of Sep-25 and Sep-26 equity.', italic=True, wrap=True)
ws.merge_cells('A58:I60')
widths(ws, {'A': 62, **{c: 13 for c in 'BCDEFGHI'}})
ws.freeze_panes = 'B5'

# =============================== INPUTS ================================
ws = inp
put(ws, 'A1', 'Inputs and assumptions', bold=True, size=14)
put(ws, 'A2', 'Blue = typed input (change these). Black = formula. Green = link to another sheet. Yellow cells are the key judgment calls.', italic=True)
header(ws, 3, ['Market and discount rate', 'Value', 'Source / note'])
rows = [
    (4, 'Valuation date', datetime.date(2026, 12, 4), 'yyyy-mm-dd', 'Yahoo Finance close, Dec 4 2026'),
    (5, 'Current share price ($)', M['pgr']['price'], F_PS, 'Yahoo Finance, close Dec 4 2026'),
    (6, 'Raw beta (5Y monthly)', M['pgr']['beta'], F_N2, 'Yahoo Finance key statistics'),
    (7, 'Risk-free rate (10-year Treasury)', M['rf_10y'], F_P2, 'FRED DGS10, observation 2026-11-05'),
    (8, 'Equity risk premium', 0.05, F_P2, 'Assumption: long-run U.S. equity risk premium'),
    (9, 'Weight on raw beta (Blume adjustment)', 0.67, F_N2, 'Standard Blume: 0.67 x raw + 0.33 x 1.0'),
]
for r, label, v, fmt, note in rows:
    put(ws, f'A{r}', label); put(ws, f'B{r}', v, fmt); put(ws, f'C{r}', note, italic=True)
put(ws, 'A10', 'Adjusted beta'); put(ws, 'B10', '=B9*B6+(1-B9)*1', F_N2)
put(ws, 'A11', 'CAPM cost of equity'); put(ws, 'B11', '=B7+B10*B8', F_P2)
put(ws, 'C11', 'Risk-free + adjusted beta x equity risk premium', italic=True)
put(ws, 'A12', 'Minimum cost of equity (judgment floor)')
put(ws, 'B12', 0.085, F_P2, fill=LYELLOW)
put(ws, 'C12', 'Raw beta of ~0.2 gives an implausibly low CAPM rate; practitioners floor insurer cost of equity near 8-10%', italic=True)
put(ws, 'A13', 'Cost of equity used', bold=True); put(ws, 'B13', '=MAX(B11,B12)', F_P2, bold=True)
put(ws, 'A14', 'Long-term growth rate (g)'); put(ws, 'B14', 0.03, F_P2, fill=LYELLOW)
put(ws, 'C14', 'Long-run nominal growth of residual income after Year 5', italic=True)
put(ws, 'A15', 'Tax rate'); put(ws, 'B15', 0.21, F_P2, fill=LYELLOW)
put(ws, 'C15', 'FY2025 effective 20.5%; 9M 2026 21.3%', italic=True)

header(ws, 17, ['Starting point (9/30/2026, linked to Hist)', 'Value', 'Source / note'])
start = [
    (18, 'Book value of equity ($M)', '=Hist!G50', F_M1), (19, 'Shares outstanding (M)', '=Hist!G52', F_M1),
    (20, 'Total investments ($M)', '=Hist!G42', F_M1), (21, 'Debt ($M)', '=Hist!G47', F_M1),
    (22, 'Float: loss reserves + unearned premiums ($M)', '=Hist!G45+Hist!G44', F_M1),
    (23, 'LTM net premiums earned ($M)', '=Hist!I6', F_M1),
    (24, 'Float ratio (float / LTM NEP)', '=B22/B23', F_N2), (25, 'Book value per share ($)', '=B18/B19', F_PS),
]
for r, label, f, fmt in start:
    put(ws, f'A{r}', label); put(ws, f'B{r}', f, fmt)
put(ws, 'C19', 'Balance-sheet share count at 9/30/2026 (Yahoo shows 577.7M on the later 10-Q cover)', italic=True)

header(ws, 27, ['Operating assumptions (all scenarios)', 'Value', 'Reference'])
put(ws, 'A28', 'Net fee & service margin (% of NEP)'); put(ws, 'B28', 0.014, F_P2, fill=LYELLOW)
put(ws, 'C28', '=Hist!F37', F_P2); put(ws, 'D28', 'FY2025 actual', italic=True)
put(ws, 'A29', 'Interest rate on debt'); put(ws, 'B29', 0.039, F_P2, fill=LYELLOW)
put(ws, 'C29', '=Hist!H18/0.75/Hist!G47', F_P2); put(ws, 'D29', '9M 2026 annualized', italic=True)
put(ws, 'A30', 'Dividend payout ratio (% of net income)'); put(ws, 'B30', 0.60, F_P2, fill=LYELLOW)
put(ws, 'C30', 'Assumption: Progressive pays an annual variable dividend plus occasional specials', italic=True)
put(ws, 'A31', 'Reserve adequacy credibility weight'); put(ws, 'B31', 0.25, F_P2, fill=LYELLOW)
put(ws, 'C31', 'How much of the chain-ladder reserve indication is applied to value (see Reserves)', italic=True)

section(ws, 33, 'Scenario assumptions', 4)
header(ws, 34, ['Driver', 'Bear', 'Base', 'Bull'])
scen = {
    'g': [[0.040, 0.025, 0.025, 0.025, 0.025], [0.055, 0.050, 0.050, 0.045, 0.040], [0.070, 0.070, 0.065, 0.060, 0.050]],
    'lr': [[0.700, 0.720, 0.730, 0.735, 0.735], [0.680, 0.690, 0.695, 0.700, 0.700], [0.670, 0.675, 0.675, 0.680, 0.680]],
    'er': [[0.225] * 5, [0.218] * 5, [0.210] * 5],
}
for i in range(5):
    put(ws, f'A{35+i}', f'Net premiums earned growth, Year {i+1}')
    put(ws, f'A{40+i}', f'Loss & LAE ratio, Year {i+1}')
    put(ws, f'A{45+i}', f'Expense ratio, Year {i+1}')
    for k, c in enumerate('BCD'):
        put(ws, f'{c}{35+i}', scen['g'][k][i], F_P)
        put(ws, f'{c}{40+i}', scen['lr'][k][i], F_P)
        put(ws, f'{c}{45+i}', scen['er'][k][i], F_P)
put(ws, 'A50', 'Investment yield (on beginning investments)')
put(ws, 'A51', 'Terminal (long-run) return on equity')
put(ws, 'A52', 'Scenario probability')
for c, y, roe, p in zip('BCD', [0.037, 0.040, 0.042], [0.14, 0.18, 0.22], [0.25, 0.50, 0.25]):
    put(ws, f'{c}50', y, F_P2); put(ws, f'{c}51', roe, F_P, fill=LYELLOW); put(ws, f'{c}52', p, F_P)
put(ws, 'E40', '=(Hist!F12+Hist!H12-Hist!G12)/Hist!I6', F_P); put(ws, 'F40', 'LTM loss & LAE ratio', italic=True)
put(ws, 'E45', '=(Hist!I13+Hist!I14+Hist!I15)/Hist!I6', F_P); put(ws, 'F45', 'LTM expense ratio', italic=True)
put(ws, 'E35', '=Hist!H34', F_P); put(ws, 'F35', '9M 2026 NEP growth yoy', italic=True)
put(ws, 'E50', '=Hist!H7/0.75/AVERAGE(Hist!F42,Hist!G42)', F_P2); put(ws, 'F50', '9M 2026 annualized yield', italic=True)
put(ws, 'E51', '=AVERAGE(Hist!C54:F54)', F_P); put(ws, 'F51', 'Average ROE FY2022-FY2025', italic=True)
header(ws, 53, ['Market reference', 'Value', 'Source'])
put(ws, 'A54', '52-week low ($)'); put(ws, 'B54', M['pgr']['week52_low'], F_PS); put(ws, 'C54', 'Yahoo Finance', italic=True)
put(ws, 'A55', '52-week high ($)'); put(ws, 'B55', M['pgr']['week52_high'], F_PS); put(ws, 'C55', 'Yahoo Finance', italic=True)
widths(ws, {'A': 52, 'B': 14, 'C': 14, 'D': 14, 'E': 12, 'F': 30})

# =============================== PROJ ==================================
ws = proj
put(ws, 'A1', 'Five-year projections by scenario (years run October-September from the 9/30/2026 base)', bold=True, size=14)
put(ws, 'A2', 'Each block is fully formula-driven from the Inputs sheet. Net income = underwriting income + investment income + net fees - interest, less tax. '
    'Dividends reduce book value and the investment portfolio, so payout policy feeds back into earnings.', italic=True)
blocks = {'Bear': ('B', 4), 'Base': ('C', 34), 'Bull': ('D', 64)}
yl = ['Base (Sep-26)', 'Yr 1 (Sep-27)', 'Yr 2 (Sep-28)', 'Yr 3 (Sep-29)', 'Yr 4 (Sep-30)', 'Yr 5 (Sep-31)']
ycols = ['C', 'D', 'E', 'F', 'G']
for name, (ic, r0) in blocks.items():
    header(ws, r0, [f'{name} case ($M)'] + yl)
    lab = ['Year index', 'NEP growth', 'Net premiums earned', 'Loss & LAE ratio', 'Expense ratio', 'Underwriting income',
           'Approx. combined ratio', 'Float (reserves + unearned premiums)', 'Investment yield', 'Investment income',
           'Net fee & service income', 'Interest expense', 'Pretax income', 'Income tax', 'Net income', 'Dividends',
           'Beginning book value', 'Ending book value', 'Investments (ending)', 'Return on beginning equity',
           'Cost of equity', 'Equity charge (r x beginning BV)', 'Residual income', 'Discount factor',
           'PV of residual income', 'PV of dividends']
    for i, t in enumerate(lab, start=1):
        put(ws, f'A{r0+i}', t, bold=(t in ('Net income', 'Residual income', 'Ending book value')))
    # base column B
    put(ws, f'B{r0+1}', 0, '0')
    put(ws, f'B{r0+3}', '=Inputs!$B$23', F_M)
    put(ws, f'B{r0+8}', '=Inputs!$B$22', F_M)
    put(ws, f'B{r0+18}', '=Inputs!$B$18', F_M)
    put(ws, f'B{r0+19}', '=Inputs!$B$20', F_M)
    prev = 'B'
    for i, c in enumerate(ycols):
        put(ws, f'{c}{r0+1}', i + 1, '0', color=BLACK)
        put(ws, f'{c}{r0+2}', f'=Inputs!${ic}${35+i}', F_P)
        put(ws, f'{c}{r0+3}', f'={prev}{r0+3}*(1+{c}{r0+2})', F_M)
        put(ws, f'{c}{r0+4}', f'=Inputs!${ic}${40+i}', F_P)
        put(ws, f'{c}{r0+5}', f'=Inputs!${ic}${45+i}', F_P)
        put(ws, f'{c}{r0+6}', f'={c}{r0+3}*(1-{c}{r0+4}-{c}{r0+5})', F_M)
        put(ws, f'{c}{r0+7}', f'={c}{r0+4}+{c}{r0+5}', F_P)
        put(ws, f'{c}{r0+8}', f'=Inputs!$B$24*{c}{r0+3}', F_M)
        put(ws, f'{c}{r0+9}', f'=Inputs!${ic}$50', F_P2)
        put(ws, f'{c}{r0+10}', f'={c}{r0+9}*{prev}{r0+19}', F_M)
        put(ws, f'{c}{r0+11}', f'=Inputs!$B$28*{c}{r0+3}', F_M)
        put(ws, f'{c}{r0+12}', '=Inputs!$B$29*Inputs!$B$21', F_M)
        put(ws, f'{c}{r0+13}', f'={c}{r0+6}+{c}{r0+10}+{c}{r0+11}-{c}{r0+12}', F_M)
        put(ws, f'{c}{r0+14}', f'={c}{r0+13}*Inputs!$B$15', F_M)
        put(ws, f'{c}{r0+15}', f'={c}{r0+13}-{c}{r0+14}', F_M, bold=True)
        put(ws, f'{c}{r0+16}', f'={c}{r0+15}*Inputs!$B$30', F_M)
        put(ws, f'{c}{r0+17}', f'={prev}{r0+18}', F_M)
        put(ws, f'{c}{r0+18}', f'={c}{r0+17}+{c}{r0+15}-{c}{r0+16}', F_M, bold=True)
        put(ws, f'{c}{r0+19}', f'={prev}{r0+19}+({c}{r0+8}-{prev}{r0+8})+({c}{r0+15}-{c}{r0+16})', F_M)
        put(ws, f'{c}{r0+20}', f'={c}{r0+15}/{c}{r0+17}', F_P)
        put(ws, f'{c}{r0+21}', '=Inputs!$B$13', F_P2)
        put(ws, f'{c}{r0+22}', f'={c}{r0+21}*{c}{r0+17}', F_M)
        put(ws, f'{c}{r0+23}', f'={c}{r0+15}-{c}{r0+22}', F_M, bold=True)
        put(ws, f'{c}{r0+24}', f'=1/(1+{c}{r0+21})^{c}{r0+1}', '0.0000')
        put(ws, f'{c}{r0+25}', f'={c}{r0+23}*{c}{r0+24}', F_M)
        put(ws, f'{c}{r0+26}', f'={c}{r0+16}*{c}{r0+24}', F_M)
        prev = c
widths(ws, {'A': 42, **{c: 14 for c in 'BCDEFG'}})
ws.freeze_panes = 'B4'

# =============================== RESERVES ==============================
ws = res
put(ws, 'A1', 'Reserve adequacy', bold=True, size=14)
put(ws, 'A2', 'Source: FY2025 10-K loss and LAE reserve note (net of reinsurance, $M).', italic=True)
header(ws, 4, ['A. Reserve roll-forward', '2023', '2024', '2025'])
rf = R['rollforward']
lines = [(5, 'Gross reserves, beginning', 'gross_begin'), (6, 'Less reinsurance recoverables on unpaid losses', 'recov_begin'),
         (8, 'Incurred: current accident year', 'inc_current'), (9, 'Incurred: prior years (development)', 'inc_prior'),
         (11, 'Paid: current accident year', 'paid_current'), (12, 'Paid: prior years', 'paid_prior'),
         (15, 'Plus reinsurance recoverables on unpaid losses', 'recov_end'), (17, 'Net reserves, ending (as reported)', 'net_end')]
for r, t, k in lines:
    put(ws, f'A{r}', t)
    for y, c in zip(['2023', '2024', '2025'], 'BCD'):
        put(ws, f'{c}{r}', rf[y][k], F_M)
put(ws, 'A7', 'Net reserves, beginning', bold=True); put(ws, 'A10', 'Total incurred', bold=True)
put(ws, 'A13', 'Total paid', bold=True); put(ws, 'A14', 'Net reserves, ending (calculated)', bold=True)
put(ws, 'A16', 'Gross reserves, ending', bold=True)
put(ws, 'A18', 'Prior-year development as % of beginning net reserves (+ adverse / - favorable)', bold=True)
for c in 'BCD':
    put(ws, f'{c}7', f'={c}5-{c}6', F_M, bold=True)
    put(ws, f'{c}10', f'={c}8+{c}9', F_M, bold=True)
    put(ws, f'{c}13', f'={c}11+{c}12', F_M, bold=True)
    put(ws, f'{c}14', f'={c}7+{c}10-{c}13', F_M, bold=True)
    put(ws, f'{c}16', f'={c}14+{c}15', F_M, bold=True)
    put(ws, f'{c}18', f'={c}9/{c}7', F_P, bold=True)

header(ws, 21, ['B. Paid chain-ladder: Personal Lines vehicles, direct liability', '1', '2', '3', '4', '5'])
put(ws, 'A22', 'Cumulative paid claims by accident year and development age (years)', italic=True)
tri = R['triangle_personal_lines_vehicles_direct_liability']
for i, ay in enumerate(['2021', '2022', '2023', '2024', '2025']):
    r = 23 + i
    put(ws, f'A{r}', f'Accident year {ay}')
    for j, v in enumerate(tri['paid'][ay]):
        put(ws, f'{"BCDEF"[j]}{r}', v, F_M)
put(ws, 'A29', 'Age-to-age factor (volume weighted)', bold=True)
put(ws, 'B29', '=SUM(C23:C26)/SUM(B23:B26)', '0.0000'); put(ws, 'C29', '=SUM(D23:D25)/SUM(C23:C25)', '0.0000')
put(ws, 'D29', '=SUM(E23:E24)/SUM(D23:D24)', '0.0000'); put(ws, 'E29', '=F23/E23', '0.0000')
put(ws, 'A30', 'Tail factor beyond age 5 (assumption)'); put(ws, 'F30', 1.01, '0.0000', fill=LYELLOW)
put(ws, 'A31', 'Cumulative factor to ultimate', bold=True)
put(ws, 'F31', '=F30', '0.0000'); put(ws, 'E31', '=E29*F31', '0.0000'); put(ws, 'D31', '=D29*E31', '0.0000')
put(ws, 'C31', '=C29*D31', '0.0000'); put(ws, 'B31', '=B29*C31', '0.0000')
header(ws, 33, ['Accident year', 'Latest paid', 'Age', 'Chain-ladder ultimate', 'Carried ultimate (latest incurred)', 'Carried unpaid', 'Redundancy (+) / deficiency (-)'])
latest_cols = ['F', 'E', 'D', 'C', 'B']
carried = [tri['incurred'][ay][-1] for ay in ['2021', '2022', '2023', '2024', '2025']]
for i, ay in enumerate(['2021', '2022', '2023', '2024', '2025']):
    r = 34 + i
    put(ws, f'A{r}', ay)
    put(ws, f'B{r}', f'={latest_cols[i]}{23+i}', F_M)
    put(ws, f'C{r}', 5 - i, '0', color=BLACK)
    put(ws, f'D{r}', f'=B{r}*INDEX($B$31:$F$31,C{r})', F_M)
    put(ws, f'E{r}', carried[i], F_M)
    put(ws, f'F{r}', f'=E{r}-B{r}', F_M)
    put(ws, f'G{r}', f'=E{r}-D{r}', F_M)
put(ws, 'A39', 'Total', bold=True)
for c in 'BDEFG':
    put(ws, f'{c}39', f'=SUM({c}34:{c}38)', F_M, bold=True)
header(ws, 41, ['C. Adjustment carried into valuation', 'Value'])
put(ws, 'A42', 'Indicated redundancy as % of carried unpaid (this line)'); put(ws, 'B42', '=G39/F39', F_P)
put(ws, 'A43', 'Latest audited net reserves, all lines ($M)'); put(ws, 'B43', '=D14', F_M)
put(ws, 'A44', 'Credibility weight'); put(ws, 'B44', '=Inputs!B31', F_P)
put(ws, 'A45', 'Pretax adjustment ($M)'); put(ws, 'B45', '=B42*B43*B44', F_M)
put(ws, 'A46', 'After-tax adjustment to equity value ($M)', bold=True); put(ws, 'B46', '=B45*(1-Inputs!B15)', F_M, bold=True)
put(ws, 'A48', 'Reading this: a paid chain-ladder on one line of business with only five diagonals is a rough guide. Progressive has shifted claim '
    'payment speed, which can overstate redundancy. The carried reserves have also developed favorably in 2024 and 2025 (section A). '
    'That is why only a quarter of the indication is applied by default.', italic=True, wrap=True)
ws.merge_cells('A48:G51')
widths(ws, {'A': 66, 'B': 14, 'C': 12, 'D': 22, 'E': 30, 'F': 16, 'G': 30})

# =============================== VALUATION =============================
ws = val
put(ws, 'A1', 'Valuation: residual income model (primary) with dividend discount cross-check', bold=True, size=14)
put(ws, 'A2', 'Value = book value + PV of residual income (Yr1-5) + PV of terminal value. Residual income = net income - cost of equity x beginning book value.', italic=True)
header(ws, 4, ['Residual income model ($M unless noted)', 'Bear', 'Base', 'Bull', 'Prob-weighted'])
for k, (name, (ic, r0)) in enumerate(blocks.items()):
    c = 'BCD'[k]
    put(ws, f'{c}5', '=Inputs!$B$18', F_M)
    put(ws, f'{c}6', f'=SUM(Proj!C{r0+25}:G{r0+25})', F_M)
    put(ws, f'{c}7', f'=Inputs!{ic}51', F_P)
    put(ws, f'{c}8', f'=Proj!G{r0+18}', F_M)
    put(ws, f'{c}9', f'=({c}7-Inputs!$B$13)*{c}8', F_M)
    put(ws, f'{c}10', f'={c}9/(Inputs!$B$13-Inputs!$B$14)', F_M)
    put(ws, f'{c}11', f'={c}10*Proj!G{r0+24}', F_M)
    put(ws, f'{c}12', f'={c}5+{c}6+{c}11', F_M, bold=True)
    put(ws, f'{c}13', '=Reserves!$B$46', F_M)
    put(ws, f'{c}14', f'={c}12+{c}13', F_M, bold=True)
    put(ws, f'{c}15', '=Inputs!$B$19', F_M1)
    put(ws, f'{c}16', f'={c}14/{c}15', F_PS, bold=True, fill=LYELLOW)
    put(ws, f'{c}17', f'={c}16/Inputs!$B$5-1', F_P)
    put(ws, f'{c}18', f'={c}16/Inputs!$B$25', F_X)
    put(ws, f'{c}21', f'=SUM(Proj!C{r0+26}:G{r0+26})', F_M)
    put(ws, f'{c}22', f'=Proj!G{r0+16}*(1+Inputs!$B$14)', F_M)
    put(ws, f'{c}23', f'={c}22/(Inputs!$B$13-Inputs!$B$14)', F_M)
    put(ws, f'{c}24', f'={c}23*Proj!G{r0+24}', F_M)
    put(ws, f'{c}25', f'={c}21+{c}24', F_M, bold=True)
    put(ws, f'{c}26', f'={c}25/{c}15', F_PS, bold=True, fill=LYELLOW)
    put(ws, f'{c}27', f'={c}26/Inputs!$B$5-1', F_P)
    put(ws, f'{c}28', f'={c}26/{c}16-1', F_P)
labs = {5: 'Starting book value (9/30/2026)', 6: 'PV of residual income, Years 1-5', 7: 'Terminal (long-run) ROE',
        8: 'Book value at end of Year 5', 9: 'Terminal-year residual income (Year 6)', 10: 'Terminal value at Year 5',
        11: 'PV of terminal value', 12: 'Equity value before reserve adjustment', 13: 'Reserve adequacy adjustment (after tax)',
        14: 'Adjusted equity value', 15: 'Shares outstanding (M)', 16: 'Value per share ($)', 17: 'Upside / downside vs current price',
        18: 'Implied price-to-book on current book value'}
for r, t in labs.items():
    put(ws, f'A{r}', t, bold=r in (12, 14, 16))
header(ws, 20, ['Dividend discount model cross-check', 'Bear', 'Base', 'Bull', 'Prob-weighted'])
labs2 = {21: 'PV of dividends, Years 1-5', 22: 'Year 6 dividend (Year 5 dividend x (1+g))', 23: 'Terminal value at Year 5',
         24: 'PV of terminal value', 25: 'Equity value (DDM)', 26: 'Value per share, DDM ($)', 27: 'Upside / downside vs current price',
         28: 'DDM value vs residual income value'}
for r, t in labs2.items():
    put(ws, f'A{r}', t, bold=r in (25, 26))
put(ws, 'E16', '=SUMPRODUCT(Inputs!B52:D52,B16:D16)', F_PS, bold=True, fill=LYELLOW)
put(ws, 'E17', '=E16/Inputs!B5-1', F_P)
put(ws, 'E26', '=SUMPRODUCT(Inputs!B52:D52,B26:D26)', F_PS, bold=True, fill=LYELLOW)
put(ws, 'E27', '=E26/Inputs!B5-1', F_P)
put(ws, 'A30', 'Why the two methods differ: the residual income model gives credit for retained capital building book value that keeps earning '
    'above the cost of equity. The dividend model, as set up here, grows the Year 5 dividend at g, so it ignores the capital a 60% payout leaves '
    'in the business. Read the DDM as a conservative cross-check, not a second independent answer.', italic=True, wrap=True)
ws.merge_cells('A30:E33')
widths(ws, {'A': 56, 'B': 16, 'C': 16, 'D': 16, 'E': 16})

# =============================== COMPS =================================
ws = comps
put(ws, 'A1', 'Peer comparison: price-to-book versus return on equity', bold=True, size=14)
put(ws, 'A2', 'Yahoo Finance data, close Dec 4 2026 (price, book value per share and trailing ROE as published). P/B = price / book value per share.', italic=True)
header(ws, 4, ['Ticker', 'Company', 'Price ($)', 'Book value / share ($)', 'Price / book', 'ROE (trailing)', 'Beta (5Y)'])
for i, p in enumerate(M['peers']):
    r = 5 + i
    put(ws, f'A{r}', p['t'], bold=True); put(ws, f'B{r}', p['name'])
    put(ws, f'C{r}', p['price'], F_PS); put(ws, f'D{r}', p['bvps'], F_PS)
    put(ws, f'E{r}', f'=C{r}/D{r}', F_X); put(ws, f'F{r}', p['roe'], F_P); put(ws, f'G{r}', p['beta'], F_N2)
put(ws, 'A12', 'PGR', bold=True); put(ws, 'B12', 'Progressive (target, not in regression)')
put(ws, 'C12', '=Inputs!B5', F_PS); put(ws, 'D12', '=Inputs!B25', F_PS); put(ws, 'E12', '=C12/D12', F_X)
put(ws, 'F12', '=Hist!G54', F_P); put(ws, 'G12', '=Inputs!B6', F_N2)
header(ws, 14, ['Peer statistics', 'Value'])
put(ws, 'A15', 'Median P/B'); put(ws, 'B15', '=MEDIAN(E5:E10)', F_X)
put(ws, 'A16', '25th percentile P/B'); put(ws, 'B16', '=QUARTILE(E5:E10,1)', F_X)
put(ws, 'A17', '75th percentile P/B'); put(ws, 'B17', '=QUARTILE(E5:E10,3)', F_X)
header(ws, 19, ['Regression: P/B = a + b x ROE', 'Value'])
put(ws, 'A20', 'Slope (b)'); put(ws, 'B20', '=SLOPE(E5:E10,F5:F10)', '0.000')
put(ws, 'A21', 'Intercept (a)'); put(ws, 'B21', '=INTERCEPT(E5:E10,F5:F10)', '0.000')
put(ws, 'A22', 'R-squared'); put(ws, 'B22', '=RSQ(E5:E10,F5:F10)', '0.000')
put(ws, 'A23', 'Standard error of estimate (P/B)'); put(ws, 'B23', '=STEYX(E5:E10,F5:F10)', '0.000')
put(ws, 'A24', 'Number of peers'); put(ws, 'B24', '=COUNT(E5:E10)', '0')
header(ws, 26, ['Implied PGR value ($ per share)', 'Low', 'Point', 'High'])
put(ws, 'A27', 'Regression: P/B at PGR ROE, +/- 1 standard error')
put(ws, 'B27', '=(B21+B20*F12-B23)*D12', F_PS); put(ws, 'C27', '=(B21+B20*F12)*D12', F_PS); put(ws, 'D27', '=(B21+B20*F12+B23)*D12', F_PS)
put(ws, 'A28', 'Peer P/B interquartile range x PGR book value')
put(ws, 'B28', '=B16*D12', F_PS); put(ws, 'C28', '=B15*D12', F_PS); put(ws, 'D28', '=B17*D12', F_PS)
put(ws, 'A30', 'Caution: six peers is a small sample and the fit is weak. PGR earns a much higher ROE and has grown faster than every peer, so the '
    'market pays a premium to book that a simple ROE line does not capture. Treat this as a reference range, not a target.', italic=True, wrap=True)
ws.merge_cells('A30:G33')
widths(ws, {'A': 48, 'B': 36, 'C': 14, 'D': 20, 'E': 14, 'F': 16, 'G': 12})

# =============================== SENSITIVITY ===========================
ws = sens
put(ws, 'A1', 'Sensitivity analysis (Base case, residual income value per share)', bold=True, size=14)
put(ws, 'A2', 'Each cell recomputes the full residual income valuation with live formulas, so no Excel Data Table is needed.', italic=True)
r0 = 34
ni, bb, ix, b5 = f'Proj!$C${r0+15}:$G${r0+15}', f'Proj!$C${r0+17}:$G${r0+17}', f'Proj!$C${r0+1}:$G${r0+1}', f'Proj!$G${r0+18}'


def vform(rcell, roe, g):
    return (f'=(Inputs!$B$18+SUMPRODUCT(({ni}-{rcell}*{bb})/(1+{rcell})^{ix})+({roe}-{rcell})*{b5}/({rcell}-{g})/(1+{rcell})^5'
            f'+Valuation!$C$13)/Inputs!$B$19')


section(ws, 4, 'Table 1: cost of equity (down) vs terminal ROE (across)', 7)
put(ws, 'B5', 'Cost of equity', bold=True)
for j, v in enumerate([0.14, 0.16, 0.18, 0.20, 0.22]):
    put(ws, f'{"CDEFG"[j]}5', v, F_P, bold=True, fill=LGREY)
for i, v in enumerate([0.070, 0.075, 0.080, 0.085, 0.090, 0.095, 0.100]):
    r = 6 + i
    put(ws, f'B{r}', v, F_P2, bold=True, fill=LGREY)
    for j in range(5):
        c = 'CDEFG'[j]
        put(ws, f'{c}{r}', vform(f'$B{r}', f'{c}$5', 'Inputs!$B$14'), F_PS)
section(ws, 14, 'Table 2: cost of equity (down) vs long-term growth (across), terminal ROE = Base', 7)
put(ws, 'B15', 'Cost of equity', bold=True)
for j, v in enumerate([0.020, 0.025, 0.030, 0.035, 0.040]):
    put(ws, f'{"CDEFG"[j]}15', v, F_P2, bold=True, fill=LGREY)
for i, v in enumerate([0.070, 0.075, 0.080, 0.085, 0.090, 0.095, 0.100]):
    r = 16 + i
    put(ws, f'B{r}', v, F_P2, bold=True, fill=LGREY)
    for j in range(5):
        c = 'CDEFG'[j]
        put(ws, f'{c}{r}', vform(f'$B{r}', 'Inputs!$C$51', f'{c}$15'), F_PS)
put(ws, 'B25', 'Tie-out cell (inputs as set on Inputs sheet)', bold=True)
put(ws, 'F25', vform('Inputs!$B$13', 'Inputs!$C$51', 'Inputs!$B$14'), F_PS)
put(ws, 'B26', 'Base value on Valuation sheet'); put(ws, 'F26', '=Valuation!C16', F_PS)
put(ws, 'B28', 'Current share price for reference'); put(ws, 'F28', '=Inputs!B5', F_PS)
for rng in ['C6:G12', 'C16:G22']:
    ws.conditional_formatting.add(rng, ColorScaleRule(start_type='min', start_color='F8CBAD', mid_type='percentile', mid_value=50,
                                                      mid_color='FFFFFF', end_type='max', end_color='C6E0B4'))
widths(ws, {'A': 4, 'B': 40, **{c: 13 for c in 'CDEFG'}})

# =============================== SUMMARY ===============================
ws = summ
put(ws, 'A1', 'Progressive (PGR) valuation summary', bold=True, size=16)
put(ws, 'A2', '="Residual income model with scenarios | price as of "&TEXT(Inputs!B4,"mmm d, yyyy")&" | all values live-linked"', italic=True)
header(ws, 4, ['Scenario', 'RI value / share', 'DDM value / share', 'RI vs price', 'Implied P/B'])
for i, (nm, c) in enumerate(zip(['Bear', 'Base', 'Bull'], 'BCD')):
    r = 5 + i
    put(ws, f'A{r}', nm, bold=True)
    put(ws, f'B{r}', f'=Valuation!{c}16', F_PS); put(ws, f'C{r}', f'=Valuation!{c}26', F_PS)
    put(ws, f'D{r}', f'=Valuation!{c}17', F_P); put(ws, f'E{r}', f'=Valuation!{c}18', F_X)
put(ws, 'A8', 'Probability-weighted', bold=True)
put(ws, 'B8', '=Valuation!E16', F_PS, bold=True, fill=LYELLOW); put(ws, 'C8', '=Valuation!E26', F_PS, bold=True)
put(ws, 'D8', '=Valuation!E17', F_P, bold=True); put(ws, 'E8', '=B8/Inputs!B25', F_X)
header(ws, 10, ['Key facts', 'Value'])
facts = [(11, 'Current share price', '=Inputs!B5', F_PS), (12, 'Book value per share (9/30/2026)', '=Inputs!B25', F_PS),
         (13, 'Price / book', '=Inputs!B5/Inputs!B25', F_X), (14, 'ROE, last twelve months', '=Hist!G54', F_P),
         (15, 'Approx. combined ratio, last twelve months', '=Hist!I32', F_P), (16, 'Cost of equity used', '=Inputs!B13', F_P2),
         (17, 'Long-term growth rate', '=Inputs!B14', F_P2)]
for r, t, f, fmt in facts:
    put(ws, f'A{r}', t); put(ws, f'B{r}', f, fmt)
put(ws, 'A19', '="Result: probability-weighted residual income value of $"&TEXT(B8,"0")&" per share versus a price of $"&TEXT(B11,"0.00")&" ("&TEXT(D8,"+0%;-0%")&"). '
    'Bear to bull range: $"&TEXT(B5,"0")&" to $"&TEXT(B7,"0")&"."', bold=True, wrap=True)
ws.merge_cells('A19:E21')
header(ws, 23, ['Football field ($ per share)', 'Low', 'High', 'Spread'])
ff = [(24, '52-week trading range', '=Inputs!B54', '=Inputs!B55'),
      (25, 'Residual income model (bear to bull)', '=MIN(Valuation!B16:D16)', '=MAX(Valuation!B16:D16)'),
      (26, 'Dividend discount model (bear to bull)', '=MIN(Valuation!B26:D26)', '=MAX(Valuation!B26:D26)'),
      (27, 'P/B vs ROE regression (+/- 1 std error)', '=Comps!B27', '=Comps!D27'),
      (28, 'Peer P/B interquartile range', '=Comps!B28', '=Comps!D28')]
for r, t, lo, hi in ff:
    put(ws, f'A{r}', t); put(ws, f'B{r}', lo, F_PS); put(ws, f'C{r}', hi, F_PS); put(ws, f'D{r}', f'=C{r}-B{r}', F_PS)
put(ws, 'A29', 'Current share price', bold=True); put(ws, 'B29', '=Inputs!B5', F_PS, bold=True)
put(ws, 'A31', 'Not investment advice. Educational model built from public filings; every driver is an assumption on the Inputs sheet.', italic=True)
widths(ws, {'A': 46, 'B': 18, 'C': 18, 'D': 14, 'E': 14})

bar = BarChart(); bar.type = 'bar'; bar.grouping = 'stacked'; bar.overlap = 100
bar.title = 'Valuation football field ($ per share)'
cats = Reference(ws, min_col=1, min_row=24, max_row=28)
s1 = Series(Reference(ws, min_col=2, min_row=24, max_row=28), title='Low')
s1.graphicalProperties = GraphicalProperties(noFill=True); s1.graphicalProperties.line.noFill = True
s2 = Series(Reference(ws, min_col=4, min_row=24, max_row=28), title='Range')
s2.graphicalProperties = GraphicalProperties(solidFill='2F5597')
bar.series.append(s1); bar.series.append(s2); bar.set_categories(cats)
bar.legend = None; bar.y_axis.scaling.min = 100; bar.y_axis.scaling.max = 450
bar.y_axis.title = '$ per share'; bar.y_axis.delete = False; bar.x_axis.delete = False
bar.x_axis.scaling.orientation = 'maxMin'
bar.height, bar.width = 8.5, 19
ws.add_chart(bar, 'G3')

cr = BarChart(); cr.type = 'col'; cr.title = 'Approx. combined ratio by year'
cr.add_data(Reference(hist, min_col=2, max_col=6, min_row=32), from_rows=True, titles_from_data=False)
cr.set_categories(Reference(hist, min_col=2, max_col=6, min_row=4))
cr.legend = None; cr.y_axis.number_format = '0%'; cr.y_axis.scaling.min = 0.6
cr.y_axis.delete = False; cr.x_axis.delete = False; cr.height, cr.width = 7.5, 12
ws.add_chart(cr, 'G21')
bv = BarChart(); bv.type = 'col'; bv.title = 'Book value per share ($)'
bv.add_data(Reference(hist, min_col=2, max_col=7, min_row=53), from_rows=True, titles_from_data=False)
bv.set_categories(Reference(hist, min_col=2, max_col=7, min_row=41))
bv.legend = None; bv.y_axis.delete = False; bv.x_axis.delete = False; bv.height, bv.width = 7.5, 12
ws.add_chart(bv, 'N21')

# =============================== CHECKS ================================
ws = chk
put(ws, 'A1', 'Model integrity checks', bold=True, size=14)
header(ws, 3, ['Check', 'Value A', 'Value B', 'Difference', 'Tolerance', 'Status'])
checks = [
    ('Balance sheets balance (sum of absolute gaps, Hist)', '=SUMPRODUCT(ABS(Hist!B56:G56))', '=0', 1),
    ('Computed total revenues equal reported (sum of abs differences)', '=SUMPRODUCT(ABS(Hist!B11:H11-Hist!B25:H25))', '=0', 1.5),
    ('Computed net income equals reported (sum of abs differences)', '=SUMPRODUCT(ABS(Hist!B23:H23-Hist!B24:H24))', '=0', 1.5),
    ('Book value per share ties to Yahoo Finance (59.56)', '=Hist!G53', M['pgr']['bvps_mrq'], 0.05),
    ('LTM ROE ties to Yahoo Finance (33.24%)', '=Hist!G54', M['pgr']['roe_ttm'], 0.001),
    ('LTM diluted EPS ties to Yahoo Finance (19.85)', '=Hist!I26', 19.85, 0.01),
    ('Reserve roll-forward ties to reported ending net reserves', '=SUMPRODUCT(ABS(Reserves!B14:D14-Reserves!B17:D17))', '=0', 1),
    ('Reserve incurred ties to income statement losses and LAE', '=SUMPRODUCT(ABS(Reserves!B10:D10-Hist!D12:F12))', '=0', 2),
    ('Bear book value roll-forward identity (Yr5)', '=Proj!G22', '=Proj!B22+SUM(Proj!C19:G19)-SUM(Proj!C20:G20)', 0.5),
    ('Base book value roll-forward identity (Yr5)', '=Proj!G52', '=Proj!B52+SUM(Proj!C49:G49)-SUM(Proj!C50:G50)', 0.5),
    ('Bull book value roll-forward identity (Yr5)', '=Proj!G82', '=Proj!B82+SUM(Proj!C79:G79)-SUM(Proj!C80:G80)', 0.5),
    ('Sensitivity grid ties to Base valuation', '=Sensitivity!F25', '=Valuation!C16', 0.01),
    ('Scenario probabilities sum to 100%', '=SUM(Inputs!B52:D52)', '=1', 0.0001),
    ('Cost of equity exceeds long-term growth', '=Inputs!B13', '=Inputs!B14', None),
    ('Scenario ordering: Bear < Base < Bull value per share', '=Valuation!B16', '=Valuation!D16', 'ORDER'),
    ('Dividend model within 40% of residual income model (Base)', '=Valuation!C26', '=Valuation!C16', 'RATIO'),
]
for i, (t, a, b, tol) in enumerate(checks):
    r = 4 + i
    put(ws, f'A{r}', t)
    put(ws, f'B{r}', a, '#,##0.0000'); put(ws, f'C{r}', b, '#,##0.0000')
    if tol is None:
        put(ws, f'D{r}', f'=B{r}-C{r}', '0.0000'); put(ws, f'E{r}', 'B > C')
        put(ws, f'F{r}', f'=IF(B{r}>C{r},"PASS","FAIL")', bold=True)
    elif tol == 'ORDER':
        put(ws, f'D{r}', f'=C{r}-B{r}', '0.00'); put(ws, f'E{r}', 'Bear<Base<Bull')
        put(ws, f'F{r}', '=IF(AND(Valuation!B16<Valuation!C16,Valuation!C16<Valuation!D16),"PASS","FAIL")', bold=True)
    elif tol == 'RATIO':
        put(ws, f'D{r}', f'=B{r}/C{r}-1', F_P); put(ws, f'E{r}', 0.40, F_P)
        put(ws, f'F{r}', f'=IF(ABS(D{r})<=E{r},"PASS","FAIL")', bold=True)
    else:
        put(ws, f'D{r}', f'=B{r}-C{r}', '0.0000'); put(ws, f'E{r}', tol, '0.0000')
        put(ws, f'F{r}', f'=IF(ABS(D{r})<=E{r},"PASS","FAIL")', bold=True)
r = 4 + len(checks)
put(ws, f'A{r}', 'No error values on Valuation, Proj, Sensitivity, Comps, Summary')
put(ws, f'B{r}', '=SUMPRODUCT(--ISERROR(Valuation!B5:E28))+SUMPRODUCT(--ISERROR(Proj!B4:G93))+SUMPRODUCT(--ISERROR(Sensitivity!C6:G22))'
    '+SUMPRODUCT(--ISERROR(Comps!B15:D28))+SUMPRODUCT(--ISERROR(Summary!A5:E29))', '0')
put(ws, f'C{r}', '=0', '0'); put(ws, f'D{r}', f'=B{r}-C{r}', '0'); put(ws, f'E{r}', 0, '0')
put(ws, f'F{r}', f'=IF(B{r}=0,"PASS","FAIL")', bold=True)
last = r
put(ws, f'A{last+2}', 'OVERALL STATUS', bold=True, size=12)
put(ws, f'F{last+2}', f'=IF(COUNTIF(F4:F{last},"FAIL")=0,"ALL CHECKS PASS","REVIEW FAILURES")', bold=True, size=12)
widths(ws, {'A': 70, 'B': 16, 'C': 16, 'D': 14, 'E': 16, 'F': 20})

# =============================== SOURCES ===============================
ws = src
put(ws, 'A1', 'Sources and data lineage', bold=True, size=14)
header(ws, 3, ['Data', 'Source', 'As of / note'])
S = [
    ('FY2025 income statement, balance sheet, reserve note', 'SEC EDGAR, Progressive 10-K, accession 0000080661-26-000086 (R3, R4, R37)', 'Filed 2026-03-02'),
    ('FY2021-FY2023 income statements, FY2022-FY2023 balance sheets', 'SEC EDGAR, 10-K accession 0000080661-24-000007 (R3, R4)', 'Filed 2024-02-26'),
    ('FY2021 balance sheet', 'SEC EDGAR, 10-K accession 0000080661-23-000006 (R4)', 'Filed 2023-02-27'),
    ('9M 2026 and 9M 2025 income, Sep-2026 balance sheet', 'SEC EDGAR, 10-Q accession 0000080661-26-000379 (R2, R3, R4)', 'Filed 2026-11-02'),
    ('Share price, beta, 52-week range, peer prices, book value, ROE', 'Yahoo Finance key-statistics pages (PGR, ALL, TRV, CB, WRB, HIG, CINF)', 'Close Dec 4 2026'),
    ('10-year Treasury yield', 'FRED series DGS10', 'Observation 2026-11-05: 4.84%'),
    ('Equity risk premium, tail factor, scenario drivers, payout', 'Analyst assumptions (Inputs and Reserves sheets)', 'Judgment, flagged in yellow'),
]
for i, (a, b, c) in enumerate(S):
    r = 4 + i
    put(ws, f'A{r}', a, wrap=True); put(ws, f'B{r}', b, wrap=True); put(ws, f'C{r}', c, wrap=True)
put(ws, 'A12', 'Colour code: blue = typed input, black = formula, green = link to another sheet, yellow fill = key assumption.', italic=True)
widths(ws, {'A': 54, 'B': 72, 'C': 34})

# =============================== COVER =================================
ws = cover
put(ws, 'B2', 'Progressive Corporation (PGR)', bold=True, size=22)
put(ws, 'B3', 'Insurance company valuation model', bold=True, size=14)
put(ws, 'B4', 'Residual income valuation, dividend discount cross-check, reserve adequacy adjustment, peer regression, scenarios and sensitivities', italic=True)
rows = [
    ('Sources', 'Where every input came from'), ('Inputs', 'All assumptions in one place; change blue cells'),
    ('Hist', 'Five years of income statements and balance sheets plus the latest quarter'),
    ('Proj', 'Bear, Base and Bull five-year projections'), ('Reserves', 'Reserve roll-forward and chain-ladder adequacy test'),
    ('Valuation', 'Residual income model and dividend discount model'), ('Comps', 'Peer price-to-book versus ROE regression'),
    ('Sensitivity', 'Value per share versus cost of equity, terminal ROE and growth'),
    ('Summary', 'Results, football field chart and headline conclusion'), ('Checks', '17 integrity checks that must all pass'),
]
put(ws, 'B6', 'Sheet guide', bold=True)
for i, (a, b) in enumerate(rows):
    put(ws, f'B{7+i}', a, bold=True); put(ws, f'C{7+i}', b)
put(ws, 'B19', 'Colour code', bold=True)
put(ws, 'B20', 'Blue text = typed input', color=BLUE); put(ws, 'B21', 'Black text = formula', color=BLACK)
put(ws, 'B22', 'Green text = link to another sheet', color=GREEN); put(ws, 'B23', 'Yellow fill = key judgment assumption', fill=LYELLOW)
put(ws, 'B25', 'Model status:', bold=True); put(ws, 'C25', '=Checks!F' + str(last + 2), bold=True)
put(ws, 'B27', 'Educational model built from public filings. Not investment advice.', italic=True)
widths(ws, {'A': 3, 'B': 24, 'C': 90})

wb.calculation.fullCalcOnLoad = True
out = 'model/PGR_Valuation.xlsx'
wb.save(out)
print('saved', out)
