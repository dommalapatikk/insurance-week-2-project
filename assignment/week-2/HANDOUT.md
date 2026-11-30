# Week 2 Assignment Handout

[Open the live evaluator site](https://insurance-week-2-project.vercel.app/) · [View the GitHub repository](https://github.com/dommalapatikk/insurance-week-2-project)

## One line description

My RAG app helps Swiss residents answer questions about basic health insurance using 11 curated BAG and Priminfo summaries in the Ask panel of a premium comparison site, with a target of 80% top-five retrieval relevance.

## Why it matters

A resident can compare a renewal premium with published offers and ask what a different deductible or insurance model would mean before choosing a plan. [Project brief](PRD.md)

## Architecture

![Week 2 flow diagram showing how the site ranks published premiums and answers questions from official guidance](assets/week-2-flow.png)

**Compare premiums.** The site reuses the existing comparison to filter and rank official 2027 premiums for the resident’s details. [Premium data](../../data/SOURCES.md)

**Ask a question.** I turned **11 English summaries of BAG and Priminfo guidance into 11 searchable chunks**, one per summary. They cover basic benefits, deductibles, insurance models, accident cover, switching and supplementary insurance. Ask searches the chunks by keyword, reranks the matches and uses up to five passages to answer with citations. When the evidence is insufficient, it offers two related questions. [Guidance summaries](../../backend/src/insurance_evidence/adapters/source_corpus.py)

The public demo searches the corpus locally. The optional Pinecone setup indexes those same chunks as vectors alongside their text and source links. [Indexing code](scripts/index_pinecone_corpus.py)

## Evaluation

On a 15-question evaluation, Ask retrieved an expected source in the top five for **11 of 11 answerable questions**. All four unsupported questions received a fallback, including a request for exact 2028 prices. This measures retrieval and fallback behavior. Live checks also found two citation labels that need correction, for telemedicine and accident cover. [Evaluation set and results](evals/README.md)

**Try it.** Ask “What is insurance?” for a source-backed answer, then “What is car insurance?” to see the fallback. [Open the demo](https://insurance-week-2-project.vercel.app/)

[Week 2 course brief](https://docs.google.com/document/d/1J86kVvwlSb8EJH8mOpZE6t4XSXzS58y0ukMvmbtmkn8/edit?tab=t.0) · [Submission form](https://forms.gle/Cxad8AnPHBB4sNzw5)
