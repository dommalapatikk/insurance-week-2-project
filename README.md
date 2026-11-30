# Week 2 Project

[Open the evaluator site](https://insurance-week-2-project.vercel.app/) · [Read the Week 2 Assignment Handout](assignment/week-2/HANDOUT.md)

Compare official 2027 Swiss basic-insurance premiums, then use **Ask** for cited explanations of deductibles, models, accident cover, and switching. The comparison ranks published prices with the original deterministic comparison logic.

## Test it

Choose **Find lower premiums**, use postcode **8001**, birth year **1980**, and include accident cover. Select **CHF 300** and **Standard** to reproduce a scope with 27 matching offers. Open **Ask** and enter `What is the basic-insurance deductible?` to verify the Priminfo citation.

The public evaluator uses the original Week 2 source-grounded retrieval and answer flow in its provider-free mode. Public questions require no access code or paid model call. The existing optional OpenAI and Pinecone provider path is separate.

## Source and results

Prices use a read-only snapshot of the [BAG 2027 premium catalogue](https://opendata.swiss/de/dataset/health-insurance-premiums), with provenance and pinned input checksums in [data/SOURCES.md](data/SOURCES.md). The same ranking code serves both releases. Results are gross monthly premiums, without subsidies or estimated medical costs.

The [15-question smoke report](assignment/week-2/evals/smoke_report.json) records retrieval and answer-or-abstain checks. Both chunking strategies passed 15/15 checks on the 11-summary corpus. This run measures retrieval and answer status; it does not grade full answer correctness or establish a reranking improvement.

## Local development

With Python 3.12+ and Node.js installed, start the backend and frontend from separate terminals.

```sh
cd backend
python -m pip install -e '.[dev]'
ASSIGNMENT_PUBLIC_DEMO=1 PYTHONPATH=src python -m uvicorn index:app --host 127.0.0.1 --port 8103
```

```sh
cd frontend
npm ci
COMPARE_API_URL=http://127.0.0.1:8103 WEEK2_RAG_URL=http://127.0.0.1:8103 WEEK2_RAG_DEMO_GATE=0 npm run dev
```

Run `python -m pytest` in `backend` and `npm test` in `frontend`. To regenerate the catalogue into a new file, install the backend `data` extra and run `PYTHONPATH=src python scripts/build_assignment_catalogue.py <official-source-directory> <new-snapshot-path>`.

