from dataclasses import replace

import pytest

from app.models.state import TurkeyState
from app.services.simulation_service import SimulationService
from app.simulation.macro_model import run_simulation

START = TurkeyState(
    year=2023,
    gdp=21000,
    inflation=52.0,
    interest_rate=42.5,
    unemployment=8.8,
    currency_usd_try=38.0,
    consumption=12000,
    investment=5000,
)


def test_one_result_per_year():
    result = SimulationService().simulate(5)

    assert [state.year for state in result] == [2024, 2025, 2026, 2027, 2028]


def test_first_year_matches_the_documented_example():
    first = SimulationService().simulate(1)[0]

    assert first.inflation == pytest.approx(35.1)
    assert first.currency_usd_try == pytest.approx(42.67, abs=0.01)


def test_same_input_gives_same_output():
    assert run_simulation(START, 10) == run_simulation(START, 10)


def test_start_state_is_not_changed():
    before = replace(START)
    run_simulation(START, 3)

    assert before == START


def test_higher_rate_lowers_inflation_and_investment():
    low = run_simulation(replace(START, interest_rate=20.0), 3)[-1]
    high = run_simulation(replace(START, interest_rate=45.0), 3)[-1]

    assert high.inflation < low.inflation
    assert high.investment < low.investment
