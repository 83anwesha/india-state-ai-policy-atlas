# Research contribution guide

This guide explains how to submit new evidence or corrections for the India State AI Policy Atlas.

## What to research

For each state, identify relevant English-language AI policies, strategies, frameworks, missions, government orders, programmes, draft instruments, and broader sectoral policies with substantive AI provisions. The initial coverage period is 2020–2026.

Prioritise primary sources: state government departments, official policy portals, government resolutions, budget documents, tenders, annual reports and official programme pages.

Keep these distinctions explicit:
- adopted vs draft vs proposed vs implemented;
- standalone AI instrument vs broader policy with AI provisions;
- policy commitment vs funded commitment vs verified operational activity;
- no identifiable provision after review vs missing/unverified evidence.

Do not code missing evidence as zero.

## How to submit research

The easiest method is to send the research material to the project maintainer through the ChatGPT conversation:
1. Provide the state and document title.
2. Paste the official government URL and, where possible, attach the PDF.
3. Identify relevant page numbers or section headings.
4. Provide concise evidence notes for the four dimensions.
5. Provide any implementation evidence as a separate item with its own source and date.
6. State whether the material is a new document, a correction, or an implementation update.

The maintainer will review the source, check for duplicates, structure the data, and update the CSV files and website.

## Evidence submission template

Copy and complete this block for each document:

```text
Submission type: New document / Correction / Implementation update
State:
Document title:
Issuing department:
Publication date/year:
Instrument type:
Status: Adopted / Published / Draft / Proposed / Government order / Programme / Other
Official source URL:
Direct PDF URL:
Language:
Date accessed:
Verification status:

SOCIAL DEVELOPMENT
Score (0–4 or blank):
Page/section:
Evidence and interpretation:

ECONOMIC GROWTH
Score (0–4 or blank):
Page/section:
Evidence and interpretation:

SAFETY AND GOVERNANCE
Score (0–4 or blank):
Page/section:
Evidence and interpretation:

RESEARCH AND INNOVATION
Score (0–4 or blank):
Page/section:
Evidence and interpretation:

Implementation strength:
Budget/funding evidence:
Target groups/beneficiaries:
Equity and inclusion mechanisms:
Responsible institution:
Monitoring/evaluation mechanism:

Researcher interpretation:
Confidence: Low / Medium / High
Uncertainties or follow-up needed:
```

## Evidence standards

- Prefer official primary sources over media reports or summaries.
- Record exact page numbers, section headings and dates.
- Paraphrase evidence in your own words; use short quotations only when necessary.
- A score must be justified by the substance, specificity and prominence of policy provisions, not keyword frequency alone.
- Record implementation evidence separately from policy aspirations.
- If a document is inaccessible, record the lead and mark it unverified; do not infer its contents.
- If the only version is in a language outside the initial English-language corpus, record it as a discovery lead and mark it outside the current coding scope.
- Do not upload copyrighted policy PDFs to this public repository unless reuse permission or an open licence is clear. Prefer linking to the official source.

## Files updated for accepted submissions

- `data/document_inventory.csv`: one row per identified document.
- `data/policy_coding.csv`: document-level scores and evidence.
- `data/corpus_disposition.csv`: screening and inclusion decisions.
- `data/state_master.csv`: state-level evidence status and selected document for the map.

The Streamlit app reads these CSVs. After an accepted update is committed to the repository, Streamlit Community Cloud normally rebuilds the app from the new commit.

## Review and transparency

All new coding is provisional until reviewed. Preserve source URLs, page references, coder confidence and uncertainty. Do not describe the Atlas as exhaustive or treat policy scores as measures of implementation, AI readiness or social outcomes.
