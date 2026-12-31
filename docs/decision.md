# Payme decision log

## Project direction

- Build Payme as a Python backend with an HTTP API that a frontend can integrate with.
- Use FastAPI for the API, Uvicorn to serve it locally, and `uv` for dependency management.
- Use PostgreSQL for persistent data as we build out the project. The current balance dictionary is temporary sample data.
- Keep business operations in the service layer and HTTP request handling in the API layer.
- Develop locally with Git. Commit meaningful changes. Create a private GitHub repository when ready to share, and consider public release later.

## API and data

- The balance endpoint is `GET /account/{account_id}/balance`.
- A successful response includes `account_id`, `balance_kobo`, and `currency`. Represent NGN amounts as integer kobo.
- Return 404 when the account does not exist. FastAPI may return 422 when request input fails declared validation.
- Account IDs such as `ACC001` are sample values. The production ID type and generation method remain open.
- An account can have many payments. Each payment has its own identity and links to the account through a foreign key in the simplified model.
- Store provider payment references with payment records so they can be reconciled with provider records. Confirm the provider's reference rules before finalizing constraints.

## Testing and payments

- Use the FastAPI test client and Arrange, Act, Assert for endpoint tests. Cover existing and missing accounts.
- Plan to integrate the payment provider sandbox. Confirm the provider documentation, authentication, reference format, and notification behavior before implementing the integration.
- Plan for idempotency so repeated payment requests or notifications cannot credit money twice. The exact database design is pending.
- Add authentication, account ownership checks, database constraints, and transaction handling before exposing real account data or processing real money.

## Open decisions

- Choose the production account ID type and generation method.
- Design the database schema, migrations, ledger, and payment status transitions.
- Confirm the sandbox provider's supported flows and webhook verification requirements.
- Define authentication, deployment, and operational controls.

Update this log when a decision changes, including the reason and date.
