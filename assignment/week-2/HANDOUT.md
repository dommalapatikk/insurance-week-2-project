# Week 2 Project Handout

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

```mermaid
flowchart LR
    UI["Comparison website"]
    UI -->|Comparison details| Catalogue["Filter official BAG prices"]
    Catalogue --> Prices["Ranked 2027 premiums"]
    UI -->|Ask question| Retrieval["Retrieve BAG and Priminfo passages"]
    Retrieval --> Check["Check the answer and citations"]
    Check --> Result["Cited answer or helpful fallback"]
```

**Comparison.** The Next.js frontend sends the comparison inputs to FastAPI. The backend uses a read-only SQLite copy of the official [BAG 2027 premium catalogue](https://opendata.swiss/de/dataset/health-insurance-premiums). It filters the published rows and ranks matching plans using the existing comparison rules. [Source provenance](../../data/SOURCES.md) · [Comparison code](../../backend/src/compare_insurance_api/application/use_cases.py)

**Ask.** The backend loads 11 English summaries of official guidance and splits them into searchable passages. For each question, BM25 searches by keyword and a second pass reorders the matches. The public answer engine returns a relevant passage or a reviewed explanation when supporting evidence is retrieved. It checks that each citation points to a retrieved passage. If the system cannot answer, it explains what it can help with and offers two questions the user can tap. [Curated sources](../../backend/src/insurance_evidence/adapters/source_corpus.py) · [Answer validation](../../backend/src/insurance_evidence/application/answer_question.py)

**Provider and prompt.** The public site uses the provider-free retrieval and answer path, so reviewers can try it without a code. The repository also includes a configurable OpenAI and Pinecone path for embeddings, vector retrieval, and model-generated answers. Its prompt instructs the model to answer only from the supplied passages and return the evidence IDs it used. [Provider setup](../../backend/src/insurance_evidence/api.py) · [Model instructions](../../backend/src/insurance_evidence/adapters/openai.py)

## Evaluation and what changed

I tested 15 questions, including 11 with expected sources and four that should receive a fallback. With either fixed-size or semantic chunking, at least one expected source appeared in the top five for all 11 answerable questions. All 15 matched their expected answer or fallback status. Both strategies produced 11 chunks on this small corpus. The smoke test measures retrieval and answer status. Answer correctness and the effect of reranking need separate evaluation. [Questions and results](evals/README.md)

An early version retrieved the basic-insurance source for “What is insurance?” but failed to use it. I updated Ask to answer that question from the retrieved passage and added tests for several phrasings. When Ask declines a question, it explains its scope and offers two ways to continue. I used Copilot for the initial project plan and RAG foundation, and Codex to integrate the existing comparison UI, test the live flows, and deploy the evaluator site.

## What reviewers can try

1. Open the [live site](https://insurance-week-2-project.vercel.app/) and select **Find lower premiums**. Use postcode **8001**, birth year **1980**, accident cover **included**, a **CHF 300** deductible, and the **Standard** model. The catalogue has 27 matching offers for those choices.
2. Open **Ask** and enter **“What is insurance?”** The answer explains Swiss basic health insurance and links to Priminfo.
3. Ask **“What is car insurance?”** Ask explains its scope and offers two questions about Swiss basic health insurance.

## Submission materials

The course brief asks for a project document covering what was built, the data, prompts or instructions, iterations, and learnings. The submission form requests a documentation Drive link, a GitHub repository link, and a Drive link to a live demo recording of up to five minutes. [Week 2 course brief](https://docs.google.com/document/d/1J86kVvwlSb8EJH8mOpZE6t4XSXzS58y0ukMvmbtmkn8/edit?tab=t.0) · [Submission form](https://forms.gle/Cxad8AnPHBB4sNzw5)
