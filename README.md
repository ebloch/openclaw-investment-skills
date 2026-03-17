# openclaw-investment-skills

Investment analysis skills for [Claude Code](https://docs.anthropic.com/en/docs/claude-code).

## Skills

### oe-yield-estimate

Quick Owner's Earnings Yield estimate for any public company. Uses the FMP API and web research to gather data just-in-time — no pre-compiled research required.

**Framework:** `Expected Return = OE Yield + Blended Growth Rate`

The skill walks through:
1. Understanding the business model
2. Selecting the right earnings metric (not one-size-fits-all)
3. Pulling financial data from FMP
4. Estimating maintenance capex with research-backed reasoning
5. Calculating true Owner's Earnings
6. Estimating growth rates from business drivers
7. Running the calculator for expected return
8. Quick durability assessment

Includes a Python calculator (`scripts/calc_oe_yield.py`) and output template.

## Prerequisites

- [Claude Code](https://docs.anthropic.com/en/docs/claude-code) CLI
- [FMP API key](https://financialmodelingprep.com/) set as `$FMP_API_KEY` in your shell environment
- Python 3

## Installation

Add the skill to your Claude Code project:

```bash
# Clone the repo
git clone https://github.com/ebloch/openclaw-investment-skills.git

# Add the skill path to your project's .claude/settings.json
# or copy the skill folder into your project's .claude/skills/ directory
```

### Configuration

Set `$OE_RESEARCH_DIR` in your shell to the directory where you want OE Yield analysis files saved:

```bash
export OE_RESEARCH_DIR="/path/to/your/investment-research"
```

## Running Tests

```bash
cd skills/oe-yield-estimate
python3 -m pytest scripts/test_calc_oe_yield.py -v
```

## License

MIT
