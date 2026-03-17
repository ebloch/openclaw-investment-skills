#!/usr/bin/env python3
"""
Owner's Earnings Yield Calculator — Expected Return = OE Yield + Blended Growth.

Gordon Growth Model variant: what annual return can you expect from buying
at today's price, given the business's owner's earnings and growth trajectory?

Usage:
    python3 calc_oe_yield.py --oe-per-share 25 --price 300 --g1 8 --g2 3.5
    python3 calc_oe_yield.py --oe-per-share 25 --price 300 --g1 8 --g2 3.5 --phase1 10 --years 30 --label "Base Case"

Arguments:
    --oe-per-share  True Owner's Earnings per share ($)
    --price         Current share price ($)
    --g1            Phase 1 growth rate (%, e.g. 8 for 8%)
    --g2            Phase 2 growth rate (%, e.g. 3.5 for 3.5%)
    --phase1        Years in phase 1 (default: 10)
    --years         Total projection years (default: 30)
    --label         Scenario label (default: "Base Case")
"""

import argparse


def calc_oe_yield(oe_per_share, price):
    """Calculate OE yield: OE per share / price * 100."""
    return oe_per_share / price * 100


def calc_blended_growth(g1, g2, phase1, total):
    """Calculate weighted average growth rate across two phases."""
    phase2 = total - phase1
    return (phase1 * g1 + phase2 * g2) / total


def calc_expected_return(oe_yield, blended_growth):
    """Calculate expected return: OE yield + blended growth rate."""
    return oe_yield + blended_growth


def project_oe(oe_per_share, g1, g2, phase1, total):
    """Project OE per share over two growth phases.

    Returns list of dicts with year, growth, oe for years 0 through total.
    """
    r1 = g1 / 100
    r2 = g2 / 100
    projections = [{'year': 0, 'growth': 0, 'oe': oe_per_share}]

    oe = oe_per_share
    for year in range(1, total + 1):
        g = r1 if year <= phase1 else r2
        g_pct = g1 if year <= phase1 else g2
        oe = oe * (1 + g)
        projections.append({'year': year, 'growth': g_pct, 'oe': oe})

    return projections


def format_dollar(n):
    """Format with dollar sign."""
    return f"${n:,.2f}"


def print_results(oe_per_share, price, g1, g2, phase1, total, label):
    """Print results as markdown tables."""
    oe_yield = calc_oe_yield(oe_per_share, price)
    blended = calc_blended_growth(g1, g2, phase1, total)
    expected = calc_expected_return(oe_yield, blended)
    projections = project_oe(oe_per_share, g1, g2, phase1, total)

    print(f"\n### {label} — OE Yield Analysis")
    print(f"**Assumptions:** {format_dollar(oe_per_share)} OE/share, "
          f"{format_dollar(price)} price, "
          f"{g1:.1f}% growth (yr 1-{phase1}) → "
          f"{g2:.1f}% growth (yr {phase1 + 1}-{total})\n")

    # Summary table
    print("| Metric | Value |")
    print("|--------|------:|")
    print(f"| OE per Share | {format_dollar(oe_per_share)} |")
    print(f"| Current Price | {format_dollar(price)} |")
    print(f"| **OE Yield** | **{oe_yield:.2f}%** |")
    print(f"| Phase 1 Growth (yr 1-{phase1}) | {g1:.1f}% |")
    print(f"| Phase 2 Growth (yr {phase1 + 1}-{total}) | {g2:.1f}% |")
    print(f"| **Blended Growth Rate** | **{blended:.2f}%** |")
    print(f"| **Expected Annual Return** | **{expected:.2f}%** |")
    print()

    # Milestone projection table
    milestones = [0, 1, 5, 10, 15, 20, 25, 30]
    milestones = [m for m in milestones if m <= total]
    # Always include the last year if not already there
    if total not in milestones:
        milestones.append(total)

    print("| Year | Growth | OE per Share |")
    print("|-----:|-------:|-------------:|")
    for m in milestones:
        p = projections[m]
        growth_str = f"{p['growth']:.1f}%" if p['year'] > 0 else "—"
        print(f"| {p['year']} | {growth_str} | {format_dollar(p['oe'])} |")
    print()


def main():
    parser = argparse.ArgumentParser(
        description='Owner\'s Earnings Yield Calculator',
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument('--oe-per-share', type=float, required=True,
                        help='True Owner\'s Earnings per share ($)')
    parser.add_argument('--price', type=float, required=True,
                        help='Current share price ($)')
    parser.add_argument('--g1', type=float, required=True,
                        help='Phase 1 growth rate (%%)')
    parser.add_argument('--g2', type=float, required=True,
                        help='Phase 2 growth rate (%%)')
    parser.add_argument('--phase1', type=int, default=10,
                        help='Years in phase 1 (default: 10)')
    parser.add_argument('--years', type=int, default=30,
                        help='Total projection years (default: 30)')
    parser.add_argument('--label', type=str, default='Base Case',
                        help='Scenario label')

    args = parser.parse_args()

    print_results(args.oe_per_share, args.price, args.g1, args.g2,
                  args.phase1, args.years, args.label)


if __name__ == '__main__':
    main()
