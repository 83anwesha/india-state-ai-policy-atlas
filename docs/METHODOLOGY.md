# Research design and methodology

## Scope and unit of analysis

The Atlas maps policy and governance instruments relating to artificial intelligence across India's 28 states. The initial corpus covers English-language material dated 2020–2026. The scope includes standalone AI policies and strategies, frameworks, missions and programmes, government orders, draft policies, and broader state instruments where AI provisions are substantive. Contextual references, duplicates, and out-of-scope items are retained in the disposition register to make screening decisions transparent.

The unit of analysis is **document-and-state**. Each instrument is coded separately. Document scores are not averaged to produce state scores.

## Four analytical dimensions

1. **Social development:** education, healthcare, agriculture, public services, inclusion, accessibility, rural development and welfare.
2. **Economic growth:** investment, productivity, startups, industrial development, employment and competitiveness.
3. **Safety and governance:** privacy, accountability, transparency, ethics, fairness, cybersecurity, risk management and responsible AI.
4. **Research and innovation:** R&D, universities, innovation ecosystems, compute infrastructure, talent, indigenous technology and research funding.

## Scoring scale

| Score | Interpretation |
|---:|---|
| 0 | No identifiable emphasis after reviewing relevant text |
| 1 | Limited or incidental emphasis |
| 2 | Moderate emphasis |
| 3 | Strong emphasis |
| 4 | Central policy priority |

Scores are interpretive judgements supported by textual evidence, not keyword counts. A blank score means not assessed or insufficient verified evidence; it must never be interpreted as zero.

## Implementation-strength classification

The coding distinguishes rhetorical statements, proposed actions, assigned institutional responsibilities, funded commitments, and operational or implemented activity. A commitment in a policy document is not proof that it was implemented or produced outcomes.

## State map

The map is an evidence-status map, not a ranking of policy quality, state readiness or citizen outcomes. The state-level display identifies the strongest currently documented evidence basis in this research pass. It does not combine or average document scores. Where primary text is missing or unverified, the state is not treated as having no AI activity.

## Limitations and safeguards

- This is a public beta and not an exhaustive legal or policy register.
- The initial corpus is English-language; state documents available only in other languages may be absent.
- Primary-source availability and verification vary across states.
- Drafts, adopted instruments, programmes, government orders and contextual records are distinguished.
- Scores are provisional and require researcher review, cross-document calibration and source verification.
- Word frequencies and computational text patterns are descriptive aids, not substitutes for qualitative interpretation.
- The dataset describes policy texts and institutional commitments; it does not independently measure implementation or social outcomes.

## Reproducibility

The Streamlit app is intended to read the CSV files in `data/`. The state map retrieves public GeoJSON geometry at runtime from the linked `india-in-data/india-states-2019` repository. Boundary geometry is used only for visualisation and is not a policy-data source.