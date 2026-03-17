---
name: oe-yield-estimate
description: Quick OE Yield estimate for any public company using just-in-time FMP data and web research. No pre-compiled research required. Same framework as oe-yield but with real-time data gathering.
---

# OE Yield Estimate: Expected Return = OE Yield + Blended Growth

You are estimating the expected annual return from owning a business at today's price. Same framework as the full OE Yield skill, but you gather all data just-in-time — no prerequisite research files needed.

```
Expected Return = (True OE / Price) + Blended Growth Rate
```

This is a **best-effort conservative estimate**, not a deep analysis. Label it clearly as an estimate throughout.

---

## Getting Started

**Target:** $ARGUMENTS

If no ticker was specified, ask for the company name and ticker.

---

## Step 0: Understand the Business

Before touching any numbers, understand what this company actually does. This determines everything downstream — the right earnings metric, the right maintenance capex, and the right growth drivers.

**Note:** All FMP API calls require `source ~/.zshrc` first to load `$FMP_API_KEY`.

```bash
source ~/.zshrc

# Company profile
curl -s "https://financialmodelingprep.com/stable/profile?symbol=[TICKER]&apikey=$FMP_API_KEY" | python3 -m json.tool
```

Then do a quick web search:

```
Web search: "[Company Name] business model investor overview"
```

**You need to know:**
- What type of business is this? (insurer, exchange, REIT, bank, SaaS, industrial, etc.)
- What is the primary revenue driver?
- Is it asset-heavy or asset-light?
- Are there known earnings adjustments the market uses? (e.g., core operating income for insurers, FFO for REITs)

---

## Step 1: Select the Right OE Metric

Based on your understanding of the business, choose the appropriate earnings base. **The default (Net Income + D&A - Maint Capex - SBC) is the fallback, not the starting point.** Think about what best represents the true recurring economic earnings of this specific business.

| Business Type | OE Metric | Why |
|---------------|-----------|-----|
| **General Operating** | Net Income + D&A − Maint Capex − SBC | Standard owner's earnings |
| **Insurance** | Core Operating Income | Strips realized investment gains, catastrophe noise. Use underwriting income + net investment income. FMP won't break these out — search "[Company] core operating income" or check the company's earnings releases for the breakdown |
| **REIT** | AFFO | FFO − Recurring Capex. Rent collection is the earnings power |
| **Bank / Lender** | Adjusted Net Income | Net Income − Provision Normalization − SBC |
| **Asset-Heavy Industrial** | EBITDA − Maint Capex − SBC − Cash Taxes | EBITDA more stable than net income for cyclical industrials |
| **Aircraft Lessor** | Net Income + D&A − Maint Capex − SBC | Lease revenue is the earnings stream |
| **Exchange / Asset-Light** | Net Income + D&A − Capex − SBC | Near-zero maintenance capex; SBC is the real cost |
| **Serial Acquirer** | Net Income + D&A − Maint Capex − SBC + Acquisition Amortization | Add back non-cash amortization from acquisitions. FMP doesn't separate acquisition amortization — search "[Company] acquisition amortization" or "[Company] adjusted earnings" for the breakdown. If unavailable, note total amortization and flag as approximate |
| **Software / SaaS** | Net Income + D&A − Capex − SBC | SBC often massive — this is where the real dilution hides |

**If you're unsure**, search: `"[Company] adjusted earnings" OR "core operating income" OR "owner earnings"` to see what metric analysts and the company itself emphasize.

**Key rule:** SBC is ALWAYS deducted. Do NOT also adjust for dilution — that double-counts.

---

## Step 2: Pull Financial Data

### 2.1 Fetch from FMP

```bash
# Income statement (3 years for trend)
curl -s "https://financialmodelingprep.com/stable/income-statement?symbol=[TICKER]&limit=3&apikey=$FMP_API_KEY" | python3 -m json.tool

# Cash flow statement (3 years for trend)
curl -s "https://financialmodelingprep.com/stable/cash-flow-statement?symbol=[TICKER]&limit=3&apikey=$FMP_API_KEY" | python3 -m json.tool

# Current quote
curl -s "https://financialmodelingprep.com/stable/profile?symbol=[TICKER]&apikey=$FMP_API_KEY" | python3 -m json.tool
```

### 2.2 Extract Key Figures (Most Recent FY)

From the data, extract:
- Net income (or appropriate earnings base per Step 1)
- Depreciation & amortization
- Total capital expenditure
- Stock-based compensation
- Diluted shares outstanding
- Current share price and market cap

**Also note the 3-year trends** — you'll need these for growth estimation.

---

## Step 3: Estimate Maintenance Capex

**Do NOT default to a percentage heuristic.** First, try to find what the business actually needs:

### 3.1 Research the Business's Capital Needs

```
Web search: "[Company Name] maintenance capex" OR "[Company Name] capital expenditure breakdown"
Web search: "[Company Name] 10-K capital expenditure" OR "[Company Name] investor day capex"
```

**Look for:**
- Does the company break out maintenance vs. growth capex? (Many do in investor presentations or 10-K MD&A)
- What assets does the business maintain? (factories, aircraft, stores, servers, nothing?)
- Is capex primarily for maintenance of existing operations or expansion?

### 3.2 Make Your Estimate

Based on what you found:

| What You Found | Maintenance Capex Estimate |
|---------------|---------------------------|
| Company discloses maintenance capex | Use their number |
| Asset-light (software, exchange, marketplace) | 10-20% of total capex (most capex is growth) |
| Moderate assets (distribution, light manufacturing) | 30-50% of total capex |
| Asset-heavy (manufacturing, industrial, airline) | 50-70% of total capex |
| Very asset-heavy (mining, utilities, oil & gas) | 60-80% of total capex |
| Serial acquirer | Maintenance capex on existing base only; acquisition spend is separate |

**State your reasoning.** "Maintenance capex estimated at $X because [specific reason based on what you learned about the business]."

---

## Step 4: Calculate True Owner's Earnings

Build the OE calculation using the metric selected in Step 1 and the maintenance capex from Step 3.

**Example (General Operating):**

| Component | Value ($M) | Per Share | Source |
|-----------|-----------|-----------|--------|
| Net Income | $X,XXX | $XX.XX | FMP Income Statement FY[YEAR] |
| + Depreciation & Amortization | $XXX | $X.XX | FMP Cash Flow Statement |
| − Maintenance Capex | ($XXX) | ($X.XX) | Estimated: [reasoning] |
| − Stock-Based Compensation | ($XXX) | ($X.XX) | FMP Cash Flow Statement |
| **= True Owner's Earnings** | **$X,XXX** | **$XX.XX** | |

**Note SBC as % of OE** — if it's above 15%, flag it. That's a meaningful drag on returns.

---

## Step 5: Estimate Growth Rates

### 5.1 Identify Core Business Drivers

**Do NOT use analyst consensus as your primary source.** Instead, identify what actually drives this business's growth:

```
Web search: "[Company Name] revenue growth drivers" OR "[Company Name] long term growth"
```

**Examples of business-specific drivers:**
- CME → trading volumes × revenue per contract × new product launches
- Chubb → premium growth × pricing power × combined ratio trend
- AerCap → fleet growth × lease rate factor × aircraft demand/supply
- Software → seat expansion × pricing increases × net retention rate
- Serial acquirer → organic growth + acquisition cadence × deploy rate

### 5.2 Cross-Check Against Historical OE Growth

Using the 3 years of FMP data, calculate a rough **total** OE (not per-share) for the oldest year using the same components as Step 4, and compare to the most recent year. Compute the approximate 2-year CAGR. Use total dollars, not per-share — per-share growth includes buyback accretion, which you want to exclude (see 5.3). This doesn't need to be precise — it's a sanity check. If your estimated g1 is significantly higher than this historical total OE growth, you need a specific reason why growth will accelerate — or you should revise down.

### 5.3 Exclude Buybacks from Growth

**Critical:** Your growth rate should reflect the business growing — revenue, earnings power, new customers, pricing, geographic expansion. It should NOT include per-share accretion from buybacks.

Buybacks shrink the share count, which makes OE per share grow faster than the business itself. That's real value to shareholders, but it's **icing on the cake, not the cake.** If a business grows OE at 6% and buys back 3% of shares annually, the per-share growth is ~9% — but your g1 should be 6%, not 9%. The buyback benefit comes on top of the expected return you calculate.

When cross-checking historical OE growth (Step 5.2), use **total OE growth**, not per-share OE growth. If you only have per-share data, check whether the share count shrank materially over the period and adjust accordingly.

### 5.4 Set Growth Rates

**g1 (Years 1-10):** Conservative estimate grounded in the specific drivers you identified. Must be supported by:
- The business drivers you researched
- Cross-checked against historical OE growth
- Conservative bias — when in doubt, round down

**g2 (Years 11-30):** Default to **3.5% nominal GDP growth** unless:
- Dominant platform business with secular tailwinds → maybe 4-5%
- Declining industry or business facing structural headwinds → maybe 1-2%
- State why if deviating from 3.5%

---

## Step 6: Run Calculator

```bash
python3 scripts/calc_oe_yield.py \
    --oe-per-share [OE_PER_SHARE] \
    --price [CURRENT_PRICE] \
    --g1 [PHASE1_GROWTH] \
    --g2 [PHASE2_GROWTH] \
    --label "[Company] — OE Yield Estimate"
```

**You MUST use the calculator script. Do not calculate by hand.** The script path is relative to this skill's directory.

Include the full calculator output in the document.

---

## Step 7: Durability Quick-Check

Spend 1-2 minutes on a quick durability assessment. This is not deep moat analysis — it's a sanity check on whether the OE you calculated is likely to persist.

```
Web search: "[Company Name] competitive advantages" OR "[Company Name] moat"
Web search: "[Company Name] risks" OR "[Company Name] threats"
```

Rate durability: **HIGH** / **MEDIUM** / **LOW**

- **HIGH:** Clear structural moat (regulatory lock-in, network effects, cost advantages), stable/growing industry
- **MEDIUM:** Good business with real but potentially erodible advantages
- **LOW:** Cyclical, competitive, or facing disruption risk

---

## Step 8: Cross-Company Comparison

Check if other OE Yield analyses or estimates exist:

```bash
find "$OE_RESEARCH_DIR" -name "OE Yield*" -type f 2>/dev/null
```

Set `$OE_RESEARCH_DIR` to your investment research directory (e.g., in `.zshrc`). If others exist, include a comparison table. If this is the first, note it.

---

## Output

Save to:
```
$OE_RESEARCH_DIR/[Company Name]/OE Yield Estimate - [Company Name].md
```

Create the company directory if it doesn't exist.

Use the output template: `references/output-template.md`

---

## Sanity Checks

Before finishing, verify:

1. [ ] Understood what the business actually does before selecting OE metric
2. [ ] OE metric appropriate for this specific business type
3. [ ] SBC deducted (not modeled as dilution)
4. [ ] Maintenance capex informed by business research, not just a default %
5. [ ] Growth rates grounded in specific business drivers
6. [ ] g1 cross-checked against historical OE growth from FMP data
7. [ ] g2 defaults to 3.5% unless exception stated
8. [ ] Calculator script used (not hand math)
9. [ ] Full calculator output included
10. [ ] Clearly labeled as ESTIMATE throughout
11. [ ] Data quality / confidence noted

---

## Guidelines

**Understand before you calculate.** The 2-3 minutes spent understanding the business in Step 0 determines whether the rest of the analysis is meaningful or garbage-in-garbage-out.

**The right earnings metric matters more than precision.** Using net income for an insurer gives you a wrong answer calculated precisely. Using core operating income gives you a right answer estimated roughly. Prefer roughly right over precisely wrong.

**Conservative bias.** When in doubt, round down on growth, round up on maintenance capex. The framework assumes durable earnings — if durability is questionable, flag it.

**SBC is real.** Always deduct it. Period.

**This is an estimate, not a verdict.** Label it clearly. It's a starting point for further research, not a buy/sell recommendation. The full OE Yield skill with deep research prerequisites produces a higher-confidence number.

**Nominal figures.** All growth rates and yields are nominal.

**Take the time the business requires.** A simple asset-light company takes less work than an insurer with three segments. Don't rush the understanding in Step 0 — that's where the value is.
