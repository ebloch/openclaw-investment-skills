"""Tests for calc_oe_yield.py — OE Yield Calculator."""

import subprocess
import sys
from pathlib import Path

import pytest

# Import functions under test
sys.path.insert(0, str(Path(__file__).parent))
from calc_oe_yield import (
    calc_blended_growth,
    calc_expected_return,
    calc_oe_yield,
    project_oe,
)

SCRIPT = Path(__file__).parent / "calc_oe_yield.py"


# --- calc_oe_yield ---

class TestCalcOeYield:
    def test_basic(self):
        # $25 OE / $300 price = 8.33%
        assert calc_oe_yield(25, 300) == pytest.approx(8.3333, rel=1e-3)

    def test_high_yield(self):
        # $50 OE / $200 price = 25%
        assert calc_oe_yield(50, 200) == pytest.approx(25.0)

    def test_low_yield(self):
        # $5 OE / $500 price = 1%
        assert calc_oe_yield(5, 500) == pytest.approx(1.0)

    def test_penny_stock(self):
        # $0.10 OE / $1 price = 10%
        assert calc_oe_yield(0.10, 1.0) == pytest.approx(10.0)


# --- calc_blended_growth ---

class TestCalcBlendedGrowth:
    def test_equal_phases(self):
        # 15yr phase1, 15yr phase2 of 30 total => equal weight
        result = calc_blended_growth(10, 4, 15, 30)
        assert result == pytest.approx(7.0)

    def test_default_phases(self):
        # 10yr phase1, 20yr phase2 of 30 total
        result = calc_blended_growth(8, 3.5, 10, 30)
        expected = (10 * 8 + 20 * 3.5) / 30
        assert result == pytest.approx(expected)

    def test_asymmetric_short_phase1(self):
        # 5yr phase1, 25yr phase2
        result = calc_blended_growth(12, 3, 5, 30)
        expected = (5 * 12 + 25 * 3) / 30
        assert result == pytest.approx(expected)

    def test_same_rates(self):
        # If g1 == g2, blended should equal both
        result = calc_blended_growth(5, 5, 10, 30)
        assert result == pytest.approx(5.0)


# --- calc_expected_return ---

class TestCalcExpectedReturn:
    def test_basic(self):
        assert calc_expected_return(8.33, 5.0) == pytest.approx(13.33)

    def test_low_return(self):
        assert calc_expected_return(2.0, 3.0) == pytest.approx(5.0)


# --- project_oe ---

class TestProjectOe:
    def test_year_zero_is_baseline(self):
        projections = project_oe(25, 8, 3.5, 10, 30)
        assert projections[0] == {'year': 0, 'growth': 0, 'oe': 25}

    def test_length(self):
        projections = project_oe(25, 8, 3.5, 10, 30)
        assert len(projections) == 31  # years 0-30

    def test_phase1_growth(self):
        projections = project_oe(100, 10, 5, 10, 30)
        # Year 1: 100 * 1.10 = 110
        assert projections[1]['oe'] == pytest.approx(110.0)
        assert projections[1]['growth'] == 10

    def test_phase2_growth(self):
        projections = project_oe(100, 10, 5, 10, 30)
        # Year 11 should use g2=5%
        assert projections[11]['growth'] == 5

    def test_phase_transition(self):
        projections = project_oe(100, 10, 5, 10, 30)
        # Year 10 (last of phase1): 100 * 1.10^10
        expected_yr10 = 100 * (1.10 ** 10)
        assert projections[10]['oe'] == pytest.approx(expected_yr10, rel=1e-6)
        # Year 11 (first of phase2): yr10 * 1.05
        assert projections[11]['oe'] == pytest.approx(expected_yr10 * 1.05, rel=1e-6)

    def test_final_value(self):
        projections = project_oe(100, 10, 5, 10, 30)
        # 100 * 1.10^10 * 1.05^20
        expected = 100 * (1.10 ** 10) * (1.05 ** 20)
        assert projections[30]['oe'] == pytest.approx(expected, rel=1e-6)

    def test_custom_phases(self):
        projections = project_oe(50, 6, 3, 5, 20)
        assert len(projections) == 21
        # Year 5 still phase1, year 6 is phase2
        assert projections[5]['growth'] == 6
        assert projections[6]['growth'] == 3


# --- CLI integration ---

class TestCLI:
    def test_runs_successfully(self):
        result = subprocess.run(
            [sys.executable, str(SCRIPT),
             "--oe-per-share", "25", "--price", "300",
             "--g1", "8", "--g2", "3.5"],
            capture_output=True, text=True,
        )
        assert result.returncode == 0
        assert "OE Yield" in result.stdout
        assert "Expected Annual Return" in result.stdout

    def test_output_has_tables(self):
        result = subprocess.run(
            [sys.executable, str(SCRIPT),
             "--oe-per-share", "25", "--price", "300",
             "--g1", "8", "--g2", "3.5",
             "--label", "Test Scenario"],
            capture_output=True, text=True,
        )
        assert result.returncode == 0
        assert "Test Scenario" in result.stdout
        # Should have markdown table delimiters
        assert "|" in result.stdout
        assert "Year" in result.stdout

    def test_missing_required_arg(self):
        result = subprocess.run(
            [sys.executable, str(SCRIPT), "--oe-per-share", "25"],
            capture_output=True, text=True,
        )
        assert result.returncode != 0
