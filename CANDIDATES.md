# Candidates — One Line, No Mercy: Roast Your Codebase

Seven one-line roasts of a codebase, judged locally head-to-head
against the brief: a specific named flaw, how hard the line hits, how
true the criticism feels, landing on first read, and sounding like
someone who opened the repo at 2am. Gate: 1–180 characters, one line.

## Submitted (C, 119 chars)

`Our 'temporary' CSV parser from 2021 now runs payroll and billing, and nobody alive knows why column 7 is load-bearing.`

The flaw is concrete and dated (a 2021 stopgap now carrying payroll),
and the punchline is pure 2am repo knowledge: an undocumented column
nobody dares touch because production depends on it. It beat A on
specificity, D and F on how hard the last five words land.

## Rivals it beat

- A (131 chars): "Our API returns 200 OK for every error, so the dashboard stays green, the pager stays silent, and users do our monitoring for free." — true and lands fast, but the flaw is a genre staple; less repo-specific.
- B (113 chars): "We have 100% test coverage: one test, asserting the app starts, last touched by the bug it was supposed to catch." — clean turn, weaker 2am voice.
- D (119 chars): "The side project runs Kubernetes, a service mesh, and 14 microservices to serve one route, GET /hello, which times out." — specific, but over-engineering jokes crowd the field.
- E (122 chars): "Auth is a comment that says 'TODO: add auth' above a function returning true, and the commit history just says 'trust me'." — two beats; the second softens the first.
- F (122 chars): "I opened the repo at 2am: 4,000 lines of utils, zero tests, and a config named final_FINAL_use_this_one.env in production." — a list of three flaws; none lands as hard as one.
- G (127 chars): "Our README says 'just run make dev'; make dev opens 47 tabs, three Docker errors, and a Jira ticket from 2022 marked won't fix." — busy setup, punchline arrives late.
