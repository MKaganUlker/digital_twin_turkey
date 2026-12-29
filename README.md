# Digital Twin Türkiye

[![ci](https://github.com/MKaganUlker/digital_twin_turkey/actions/workflows/ci.yml/badge.svg)](https://github.com/MKaganUlker/digital_twin_turkey/actions/workflows/ci.yml)

A small deterministic macro simulation of the Turkish economy behind a FastAPI service. It follows
how the policy rate moves inflation, consumption, investment, unemployment and the exchange rate,
year by year.

> **An experiment, not a forecast.** The coefficients are not calibrated on real data and the
> starting values are fixed in the code.

## Run

```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --port 8000
curl "localhost:8000/simulate?years=6"
```

| Endpoint | Returns |
|---|---|
| `GET /health` | Service status |
| `GET /simulate?years=10` | One simulated state per year |
| `GET /real-data/latest` | Sample (mock) starting values |

## Example

Start: 2023, policy rate 42.5% (held constant), inflation 52%, USD/TRY 38.

| Year | GDP (billion TRY) | Inflation | USD/TRY |
|---|---|---|---|
| 2024 | 18,724 | 35.1% | 42.67 |
| 2025 | 17,265 | 23.7% | 46.21 |
| 2026 | 16,374 | 16.0% | 48.79 |
| 2027 | 15,818 | 10.8% | 50.64 |
| 2028 | 15,474 | 7.3% | 51.93 |
| 2029 | 15,273 | 4.9% | 52.82 |

## Model

Each `step()` computes one year:

1. The policy rate lowers inflation.
2. Inflation lowers consumption; the rate lowers investment.
3. GDP is a fixed multiple of consumption plus investment.
4. Inflation above 20% raises unemployment.
5. Inflation passes through to the exchange rate.

Coefficients: [`backend/app/simulation/parameters.py`](backend/app/simulation/parameters.py)

## Test

```bash
cd backend
pip install pytest
python -m pytest -q
```

## Not built yet

Real central bank and statistics data, a changeable rate path, shocks, scenario comparison and storage.
