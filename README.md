# India State AI Policy Atlas

**A comparative research atlas of state-level AI policy and governance instruments across India's 28 states (2020–2026).**

This is a public research beta. The inventory, state evidence classifications and document-level scores are provisional and require researcher verification. It is not an exhaustive legal register, a ranking of states, or an assessment of AI readiness.

## Explore the atlas

The planned Streamlit application provides an interactive state evidence map, state-level document profiles, four-dimension document comparison, a document inventory, and the research design and coding protocol.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app/main.py
```

## Deploy

Open [Streamlit Community Cloud](https://share.streamlit.io/), create an app from this repository's `main` branch, set the app file to `app/main.py`, and deploy.

## Research design

**Unit of analysis:** document-and-state. Documents are assessed individually; scores are not averaged into state scores.

**Dimensions:** (1) social development, (2) economic growth, (3) safety and governance, and (4) research and innovation.

**Scale:** 0 = no identifiable emphasis after review; 1 = limited/incidental; 2 = moderate; 3 = strong; 4 = central policy priority. Blank means not assessed or insufficient evidence, not zero.

**Status distinctions:** adopted policies, drafts, frameworks, government orders, programmes and contextual instruments are kept distinct. A policy commitment is not evidence of implementation or outcomes.

## Research safeguards

- The map communicates evidence status, not policy quality, performance or readiness.
- Scores are provisional and should be checked against source texts.
- Keyword frequency is not treated as substantive policy emphasis.
- English-language coverage limits comparability; documents available only in other languages may be missing.
- Consult the disposition register for contextual, duplicate, pending and excluded records.
- The beta should not be interpreted as an exhaustive inventory of all state action.

## Data attribution

Source links are recorded in the research inventory where available. Map boundary geometry is retrieved at runtime from [india-in-data/india-states-2019](https://github.com/india-in-data/india-states-2019) and is used for visualisation only, not as a policy source.

**Version:** Public beta 0.1 · **Dataset build:** 27 December 2026 · **Coverage:** 28 states; English-language documents; 2020–2026

See [docs/METHODOLOGY.md](docs/METHODOLOGY.md) for the coding protocol and limitations.