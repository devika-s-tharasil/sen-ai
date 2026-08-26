# SentinelAI Pay — Fraud Interception Demo (Web)

An interactive UPI-style payment simulator with SentinelAI acting as an
interception layer between transaction initiation and authorization.

## Running it

```bash
npm install
npm run dev
```

Then open http://localhost:3000.

For a production build:

```bash
npm run build
npm run start
```

## What's mocked vs. real

Everything under \`src/services/\` is a mock implementation with the exact
same function signatures and return shapes the real backend will use.
Each file has a comment marking where a \`fetch()\` call to FastAPI
replaces the mock body — see \`src/services/transactionService.ts\` for the
orchestrator that plays the role of \`POST /transactions/evaluate\`.

- \`src/lib/types.ts\` — wire contract types (transaction schema, ML
  output, rule engine output, risk breakdown, decision response)
- \`src/lib/demoData.ts\` — user profile, receivers, and the three
  deterministic test transactions (A/B/C) from the contract's section 17
- \`src/services/mlService.ts\` — mock Isolation Forest scoring
- \`src/services/ruleEngineService.ts\` — mock velocity / receiver /
  behavioral rule evaluation
- \`src/services/riskEngineService.ts\` — composite score (40/25/20/15
  weights)
- \`src/services/decisionEngineService.ts\` — APPROVE/VERIFY/BLOCK
  thresholds
- \`src/services/explanationService.ts\` — human-readable explanation
- \`src/services/auditService.ts\` — audit_logs-shaped entries
- \`src/components/sentinel/\` — all UI: home, pay, the animated
  interception pipeline, and the result/analysis screen

## Demo scenarios

Three fixed, non-random transactions are available from the home screen:

- **Transaction A · Normal** — known receiver, known device, normal
  amount → \`APPROVE\`
- **Transaction B · Suspicious** — unusual amount, occasional receiver,
  late-night → \`VERIFY\`
- **Transaction C · High Risk** — new receiver, unrecognized device,
  1,900km from home → \`BLOCK\`
