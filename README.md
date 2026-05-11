# Comparable Company Analysis & Equity Research Note

This repository contains a complete, portfolio-ready comparable company analysis and equity research note package. It demonstrates how to screen peers, calculate trading multiples, derive an implied valuation range, and translate the valuation output into an investment recommendation.

> **Important:** The analysis uses a fictional company, **Apex Fitness Holdings (AFH)**, and illustrative market data so the project can be shared publicly without relying on live market feeds or proprietary datasets.

## Project contents

| File | Purpose |
| --- | --- |
| `data/trading_comps.csv` | Peer-company dataset with enterprise value, revenue, EBITDA, net income, market capitalization, and calculated multiples. |
| `methodology/valuation_methodology.md` | Step-by-step methodology for peer selection, multiple calculation, outlier handling, and recommendation framing. |
| `notes/equity_research_note.md` | Equity research note with thesis, financial highlights, trading-comps output, risks, catalysts, and Buy/Hold/Sell recommendation. |
| `checks/validate_comps.py` | Lightweight validation script that confirms the trading-comps dataset ties mathematically. |

## Executive summary

The analysis values Apex Fitness Holdings using trading comparables across EV/Revenue, EV/EBITDA, and P/E. After applying selected peer multiples to AFH's forward financial metrics, the analysis estimates an implied equity value range of **$3.0B to $3.6B**, or **$25 to $30 per share**. Against the assumed current share price of **$22**, the note supports a **Buy** recommendation due to estimated upside of roughly **14% to 36%** before dividends.

## Core valuation outputs

| Valuation method | Selected multiple | AFH metric | Implied EV / equity value |
| --- | ---: | ---: | ---: |
| EV/Revenue | 2.4x | $1,250M revenue | $3,000M enterprise value |
| EV/EBITDA | 12.0x | $260M EBITDA | $3,120M enterprise value |
| P/E | 22.0x | $145M net income | $3,190M equity value |

## How to use this project

1. Review `methodology/valuation_methodology.md` to understand the analytical framework.
2. Open `data/trading_comps.csv` to inspect peer assumptions and calculated multiples.
3. Read `notes/equity_research_note.md` for the final investment narrative and recommendation.
4. Run the validation script before sharing or extending the analysis:

```bash
python checks/validate_comps.py
```

## Key skills demonstrated

- Peer set selection and comparable company screening.
- Enterprise value bridge construction.
- EV/Revenue, EV/EBITDA, and P/E multiple calculation.
- Median, average, and selected-multiple valuation judgment.
- Equity research writing, including thesis, risks, catalysts, and recommendation discipline.
