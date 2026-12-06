# loan-repayment-engine

FastAPI reducing-balance loan calculator with amortization and affordability calculations.

## Run locally

```sh
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```

## Architecture

```mermaid
flowchart LR
Client --> FastAPI --> Calculator
```

Demo project; review security, configuration and tests before production use. No client data.
