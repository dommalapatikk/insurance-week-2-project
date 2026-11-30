# Week 2 Assignment Handout

[Open the live evaluator site](https://insurance-week-2-project.vercel.app/) · [View the GitHub repository](https://github.com/dommalapatikk/insurance-week-2-project)

## One line description

My RAG app helps Swiss residents answer questions about basic health insurance using 11 curated BAG and Priminfo summaries in the Ask panel of a premium comparison site, with a target of 80% top-five retrieval relevance.

## Why it matters

A resident can compare a renewal premium with published offers and ask what a different deductible or insurance model would mean before choosing a plan. [Project brief](PRD.md)

## Architecture

![Week 2 flow diagram showing how the site ranks published premiums and answers questions from official guidance](assets/week-2-flow.png)

**Compare premiums.** The site reuses the existing comparison to filter and rank official 2027 premiums for the resident’s details. [Premium data](../../data/SOURCES.md)

### How Ask uses RAG

I used **11 short English summaries from five official BAG and Priminfo pages**. The chunker groups text by paragraph with a target of 700 characters. Each summary stays in one piece, so the corpus has **11 chunks**, each with a title and an official source link. [Read the exact summaries](../../backend/src/insurance_evidence/adapters/source_corpus.py)

| Source page | What was chunked | Chunks |
| --- | --- | ---: |
| Priminfo basic insurance | What basic insurance covers. How the annual deductible works. | 2 |
| Priminfo saving on basic insurance | The deductible and premium trade-off. When accident cover can be excluded. | 2 |
| BAG restricted-choice models | Overview of restricted-choice plans. Family doctor or practice (PRAXIS). Telephone or digital first contact (TEL_DIG). Pharmacy or flexible first contact (PHARM and FLEX). | 4 |
| Priminfo switching insurers | The change deadline. The steps for changing basic insurers. | 2 |
| Priminfo supplementary insurance | How supplementary cover differs from basic insurance. | 1 |

When someone asks a question, the server searches the chunks with BM25 keyword search, reranks the matches and passes up to five chunks to the answer step. Ask uses retrieved text or a prepared explanation tied to a retrieved source and checks that the citations came from those chunks. If the evidence is insufficient, it offers two related questions. [Retrieval and answer setup](../../backend/src/insurance_evidence/api.py)

The optional Pinecone setup indexes the same chunks as vectors alongside their text and source links. [Indexing code](scripts/index_pinecone_corpus.py)

## Evaluation

On a 15-question evaluation, Ask retrieved an expected source in the top five for **11 of 11 answerable questions**. All four unsupported questions received a fallback, including a request for exact 2028 prices. This measures retrieval and fallback behavior. Live checks also found two citation labels that need correction, for telemedicine and accident cover. [Evaluation set and results](evals/README.md)

**Try it.** Ask “What is insurance?” for a source-backed answer, then “What is car insurance?” to see the fallback. [Open the demo](https://insurance-week-2-project.vercel.app/)

[Week 2 course brief](https://docs.google.com/document/d/1J86kVvwlSb8EJH8mOpZE6t4XSXzS58y0ukMvmbtmkn8/edit?tab=t.0) · [Submission form](https://forms.gle/Cxad8AnPHBB4sNzw5)
