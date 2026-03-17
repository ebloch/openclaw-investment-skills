# Output Template: OE Yield Estimate

Use this template structure for OE Yield Estimate output files.

---

```markdown
# [Company] — OE Yield Estimate

**⚠️ ESTIMATE — Based on JIT research, not deep analysis**

**Date:** [YYYY-MM-DD]
**Ticker:** [TICKER]
**Current Price:** $XX.XX
**Data Source:** FMP API + web research

---

## Summary

| Metric | Value |
|--------|------:|
| True OE per Share | $XX.XX |
| Current Price | $XX.XX |
| **OE Yield** | **X.XX%** |
| Phase 1 Growth (yr 1-10) | X.X% |
| Phase 2 Growth (yr 11-30) | X.X% |
| **Blended Growth Rate** | **X.XX%** |
| **Expected Annual Return** | **X.XX%** |
| Durability Confidence | [HIGH/MEDIUM/LOW] |
| Data Quality | [HIGH/MEDIUM/LOW] |

---

## Business Understanding

**What it does:** [2-3 sentences — what is this business and how does it make money?]
**Business type:** [Insurer / Exchange / SaaS / Serial Acquirer / Industrial / etc.]
**Primary revenue driver:** [The specific thing that drives top-line growth]

---

## OE Metric Selection

**Metric Used:** [Owner's Earnings / Core Operating Income / AFFO / etc.]
**Why this metric:** [1-2 sentences — why this metric best captures the true economic earnings of THIS business, not businesses in general]

---

## True OE Buildup

| Component | Value ($M) | Per Share | Source |
|-----------|-----------|-----------|--------|
| [Starting earnings metric] | $X,XXX | $XX.XX | FMP [Statement] FY[YEAR] |
| + Depreciation & Amortization | $XXX | $X.XX | FMP Cash Flow Statement |
| − Maintenance Capex | ($XXX) | ($X.XX) | [Specific reasoning] |
| − Stock-Based Compensation | ($XXX) | ($X.XX) | FMP Cash Flow Statement |
| **= True Owner's Earnings** | **$X,XXX** | **$XX.XX** | |

**Shares Outstanding:** XXX.X M (diluted)
**SBC as % of OE:** X.X% — [flag if >15%]

### Maintenance Capex Reasoning
[2-3 sentences explaining WHY you chose this maintenance capex number. What did you find about the business's capital needs? Did the company disclose a breakdown? What assets require maintenance?]

---

## OE Yield

```
OE Yield = OE per Share / Price = $XX.XX / $XXX.XX = X.XX%
```

---

## Growth Rate Assumptions

### Phase 1: Years 1-10 — X.X%

**Core business drivers:**
- [Driver 1 — specific to this business, with data if available]
- [Driver 2]
- [Driver 3 if applicable]

**Historical OE growth (from FMP data):** X.X% CAGR over [N] years
**Cross-check:** [Does your g1 make sense vs. historical? If g1 > historical, explain why.]

### Phase 2: Years 11-30 — X.X%

**Rationale:** [Default 3.5% GDP or state exception with reasoning]

---

## Expected Return Calculation

[Paste full calc_oe_yield.py output here]

---

## Durability Quick-Check

- **Competitive advantages:** [What protects these earnings?]
- **Key risks:** [What could impair them?]
- **Earnings stability:** [How volatile is OE year-to-year?]

**Durability Confidence:** [HIGH / MEDIUM / LOW] — [1 sentence why]

---

## Data Quality

| Item | Quality | Notes |
|------|---------|-------|
| Earnings base | [H/M/L] | [e.g., "FMP data matches 10-K" or "Estimated — no segment breakdown available"] |
| Maintenance capex | [H/M/L] | [e.g., "Company discloses" or "Estimated at X% — no disclosure found"] |
| Growth drivers | [H/M/L] | [e.g., "Well-documented industry" or "Limited public data on driver X"] |
| Overall confidence | **[H/M/L]** | |

---

## Cross-Company Comparison

| Company | OE Yield | Blended Growth | Expected Return | Durability | Date |
|---------|----------|----------------|-----------------|------------|------|
| [This Company] | X.X% | X.X% | X.X% | [H/M/L] | [Date] |

---

## Sources

- Financial data: FMP API, pulled [Date]
- Current price: FMP API, [Date]
- Business research: [Web sources used]
- Calculator: `scripts/calc_oe_yield.py`

---

*This is an OE Yield **Estimate** — a quick conservative assessment using publicly available data. For higher-confidence analysis, run the full OE Yield skill with deep research prerequisites.*
```
