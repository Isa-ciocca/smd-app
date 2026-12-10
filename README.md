# smd-app

Personal finance ledger for the command line: balances, spending and monthly reports from a CSV file.

## Run it

    uv run ledger balance
    uv run ledger spending

## Roadmap

- Monthly report of income and spending
- A database instead of a CSV file
- A web API and a dashboard

## Author

<Isa-ciocca>

## Run with Docker

1. Copy the settings file and choose your own password (`.env` is never committed):
   ```
   cp .env.example .env
   ```
2. Start the database, the API and the web page:
   ```
   docker compose up --build
   ```
3. Load the example data into PostgreSQL (use your password from `.env`):
   ```
   DATABASE_URL=postgresql://ledger:<password>@localhost:5432/ledger uv run ledger import data/transactions.csv
   ```
4. Open http://localhost:8080.

`docker compose down` stops everything and keeps the data in the `pgdata` volume. `docker compose down -v` would also delete the data.
