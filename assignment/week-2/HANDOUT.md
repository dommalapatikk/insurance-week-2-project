# Week 2 Assignment Handout

[Open the live evaluator site](https://insurance-week-2-project.vercel.app/) · [View the GitHub repository](https://github.com/dommalapatikk/insurance-week-2-project)

## One line description

My RAG app helps Swiss residents answer questions about basic health insurance using 11 curated BAG and Priminfo summaries in the Ask panel of a premium comparison site, with a target of 80% top-five retrieval relevance.

## What I built

I reused my Compare Insurance site so people can see official prices and ask what their options mean in the same place. The comparison takes structured inputs such as location, birth year, accident cover, deductible, and insurance model. Ask handles questions in everyday language and links to official guidance.

## Why this project makes sense

A Swiss resident looking at a renewal notice has two questions. What would another plan cost under the same conditions, and what would change if they chose a different deductible or insurance model? The comparison answers the price question. Ask explains the choices beside the results, so the person can check the relevant guidance before deciding.

I chose this for Week 2 because the questions people ask while comparing plans can be grounded in a small set of official sources. Each answer can link to its evidence, while published premium values and rankings come from the existing comparison rules. This also gives reviewers a concrete way to test both retrieval and how the app handles questions outside its coverage. [Original project brief](PRD.md#2-problem-and-opportunity)

## Use cases

| Situation | What the resident can do |
| --- | --- |
| Check a renewal offer | Pick **Compare with my current premium** and enter the renewal amount to compare published options for the same deductible and model. |
| Understand a cheaper option | Use **Find lower premiums**, then ask **“What is a deductible?”** or **“What is a telemedicine model?”** to understand the trade-offs before changing a filter. |
| Understand accident cover | Ask **“Can I exclude accident cover?”** for an explanation and a source to check before deciding which comparison setting to use. |
| Prepare to switch insurers | Ask **“How do I switch basic insurers?”** for cited guidance on the process and verify the applicable deadline at the source. |

## Implementation

![Week 2 flowchart showing ranked official premiums on the comparison path and a cited answer or fallback on the Ask path](assets/week-2-flow.png)

[Open the flowchart image](assets/week-2-flow.png)

**Comparison.** The Next.js frontend sends structured inputs to the FastAPI location and premium search endpoints. FastAPI filters a read-only SQLite snapshot of the official BAG 2027 premium catalogue and ranks matching plans using the existing comparison rules. That is where the displayed prices come from. [BAG premium catalogue](https://opendata.swiss/de/dataset/health-insurance-premiums) · [Source provenance](../../data/SOURCES.md) · [Comparison code](../../backend/src/compare_insurance_api/application/use_cases.py)

**Ask.** The Next.js chat route forwards the current question to FastAPI's `/v1/questions` endpoint. The comparison profile and conversation history stay out of that request. The public backend splits 11 curated English summaries of BAG and Priminfo guidance into searchable passages. BM25 searches by keyword, a lexical reranker reorders the matches, and the answer stage receives up to five passages. It uses retrieved text or a reviewed explanation supported by a retrieved source. Citation IDs must match the evidence returned for that question. If Ask has insufficient evidence, it describes what it can help with and offers two questions the user can tap. Exact price questions go to the comparison. [Chat route](../../frontend/app/api/chat/route.ts) · [Retrieval setup](../../backend/src/insurance_evidence/api.py) · [Answer validation](../../backend/src/insurance_evidence/application/answer_question.py)

### What GitHub contains

- The Next.js site, FastAPI comparison and Ask code, the 2027 pricing and location snapshots, and the catalogue build script. [Frontend](../../frontend) · [Backend](../../backend) · [Packaged data](../../backend/src/compare_insurance_api/infrastructure/data) · [Catalogue build](../../backend/scripts/build_assignment_catalogue.py)
- The 11 guidance summaries and their source titles and URLs. They cover basic benefits, deductibles and premium trade-offs, accident cover, insurance models, switching deadlines and steps, and supplementary cover. The corpus contains authored summaries of official guidance. [Guidance corpus](../../backend/src/insurance_evidence/adapters/source_corpus.py)
- The evaluation questions, smoke report, test suites, and optional indexing code. Provider credentials are configured outside GitHub. [Evaluation fixtures](evals) · [RAG tests](tests) · [Indexing script](scripts/index_pinecone_corpus.py)

### What goes into Pinecone when configured

The public evaluator uses the local BM25 path and requires no access code. The optional hosted path sends guidance chunks to OpenAI for embeddings. The indexing script writes each chunk's ID, vector, document ID, position, text, and source metadata to Pinecone. Source metadata includes the publisher, title, and official URL. The index is built from the guidance summaries. The price catalogue stays in SQLite. At question time in hosted mode, the app embeds the question for retrieval and prompts the model to answer from the returned passages and include their evidence IDs. The tests below exercise the local evaluator path. [Vector adapter](../../backend/src/insurance_evidence/adapters/pinecone_vector_store.py) · [Model instructions](../../backend/src/insurance_evidence/adapters/openai.py)

## Evaluation and what changed

| Check | Verified result |
| --- | --- |
| Retrieval on 11 answerable questions | An expected source appeared in the top five for **11/11** questions with fixed-size chunking and **11/11** with semantic chunking. Both produced 11 chunks on this corpus. |
| Answer and fallback status | **15/15** questions matched the expected status and, for answered cases, included an expected source in retrieval. The four abstentions covered customer-service rankings, a guaranteed health outcome, exact 2028 premiums, and an exact-address pricing question. |
| Automated regression tests | **128 Python tests and 90 frontend tests passed.** They cover low or missing evidence, missing or invalid citations, untrusted citation URLs, oversized input, and unavailable API behavior. |
| Live Ask endpoint | “Hi” received a greeting. “What is insurance?” received an explanation with a Priminfo link. “What is car insurance?” received a scope explanation and two suggested questions. |

[Evaluation questions](evals/questions.jsonl) · [Smoke results and method](evals/README.md) · [Answer tests](tests/test_answer_question.py) · [Chat route tests](../../frontend/app/api/chat/route.test.ts) · [Public API regression tests](../../backend/tests/test_vercel_entrypoint.py)

The smoke test measures whether an expected source was retrieved and whether Ask answered or abstained. Claim-by-claim accuracy, citation support, the hosted provider path, and the effect of reranking are outside this evaluation. The live checks found two citation labels that need correction. The telemedicine answer displayed the family-doctor title on the shared BAG source page, and the accident-cover answer displayed the deductible trade-off title on the shared Priminfo source page.

An early version retrieved the basic-insurance source for “What is insurance?” but failed to use it. I updated Ask to use the retrieved passage and added tests for several phrasings. I used Copilot for the initial project plan and RAG foundation, and Codex to integrate the existing comparison UI, test the live flows, and deploy the evaluator site.

## What reviewers can try

1. Open the [live site](https://insurance-week-2-project.vercel.app/) and select **Find lower premiums**. Use postcode **8001**, birth year **1980**, accident cover **included**, a **CHF 300** deductible, and the **Standard** model. The catalogue has 27 matching offers for those choices.
2. Open **Ask** and enter **“What is insurance?”** The answer explains Swiss basic health insurance and links to Priminfo.
3. Ask **“What is car insurance?”** Ask explains its scope and offers two questions about Swiss basic health insurance.

## Submission materials

The course brief asks for a project document covering what was built, the data, prompts or instructions, iterations, and learnings. The submission form requests a documentation Drive link, a GitHub repository link, and a Drive link to a live demo recording of up to five minutes. [Week 2 course brief](https://docs.google.com/document/d/1J86kVvwlSb8EJH8mOpZE6t4XSXzS58y0ukMvmbtmkn8/edit?tab=t.0) · [Submission form](https://forms.gle/Cxad8AnPHBB4sNzw5)
