import json, urllib.request
from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="India State AI Policy Atlas", page_icon="🗺️", layout="wide")
BASE=Path(__file__).resolve().parents[1]
DATA=BASE/"data"

@st.cache_data
def load_csv(name):
    return pd.read_csv(DATA/name, keep_default_na=False)

@st.cache_data
def load_geojson():
    url="https://raw.githubusercontent.com/india-in-data/india-states-2019/master/india_states.geojson"
    with urllib.request.urlopen(url, timeout=25) as r:
        raw=json.loads(r.read().decode("utf-8"))
    wanted=set(load_csv("state_master.csv")["State"].tolist())
    grouped={}
    for f in raw.get("features",[]):
        nm=f.get("properties",{}).get("ST_NM")
        if nm in wanted:
            grouped.setdefault(nm,[]).append(f["geometry"])
    features=[]
    for nm, geoms in grouped.items():
        polys=[]
        for g in geoms:
            if g["type"]=="Polygon": polys.append(g["coordinates"])
            elif g["type"]=="MultiPolygon": polys.extend(g["coordinates"])
        features.append({"type":"Feature","properties":{"State":nm},"geometry":{"type":"MultiPolygon","coordinates":polys}})
    return {"type":"FeatureCollection","features":features}

states=load_csv("state_master.csv")
docs=load_csv("document_inventory.csv")
coding=load_csv("policy_coding.csv")
disposition=load_csv("corpus_disposition.csv")

st.markdown("# India State AI Policy Atlas")
st.caption("A comparative research atlas of state-level AI policy and governance instruments, 2020–2026")
st.warning("Public beta · Inventory and scores are provisional. A blank score means not assessed; it does not mean zero. The map shows evidence status, not state performance or AI readiness.")
page=st.sidebar.radio("Explore",["India map","State profiles","Policy comparison","Document inventory","Methodology"])

if page=="India map":
    st.subheader("State-level AI policy landscape")
    st.write("Select a state on the map or use the selector. Categories indicate the strongest currently documented evidence status in this research pass.")
    map_selected=""
    try:
        geo=load_geojson()
        cats=list(states["Map_Category"].dropna().unique())
        plot=states.copy()
        fig=px.choropleth(plot,geojson=geo,locations="State",featureidkey="properties.State",color="Map_Category",
            hover_name="State",hover_data={"Map_Category":True,"Documents_Identified":True,"Provisionally_Scored_Documents":True,"Selected_Document_Title":True},
            color_discrete_sequence=px.colors.qualitative.Safe)
        fig.update_geos(fitbounds="locations",visible=False,projection_type="mercator")
        fig.update_layout(height=650,margin=dict(l=0,r=0,t=20,b=0),legend_title_text="Evidence status",paper_bgcolor="rgba(0,0,0,0)")
        event=st.plotly_chart(fig,use_container_width=True,on_select="rerun",selection_mode="points",key="india_state_map")
        if event.selection.points:
            map_selected=event.selection.points[0].get("location","")
    except Exception as e:
        st.error("Map boundaries could not be loaded. Use the state selector below.")
        st.caption(str(e))
    names=states["State"].tolist()
    default=map_selected if map_selected in names else ("Odisha" if "Odisha" in names else names[0])
    chosen=st.selectbox("Explore a state",names,index=names.index(default))
    row=states[states.State==chosen].iloc[0]
    st.markdown(f"### {chosen}")
    st.write(f"**Evidence status:** {row['Map_Category']}")
    st.write(row["Evidence_Note"])
    a,b,c=st.columns(3)
    a.metric("Documents identified",row["Documents_Identified"])
    b.metric("Provisionally scored",row["Provisionally_Scored_Documents"])
    c.metric("Selected document",row["Selected_Document_ID"] or "Not selected")
    if row["Selected_Document_Title"]:
        st.write(f"**Document:** {row['Selected_Document_Title']}")
        if row["Selected_Document_URL"]: st.markdown(f"[Open source document]({row['Selected_Document_URL']})")

elif page=="State profiles":
    names=states.State.tolist()
    chosen=st.selectbox("Choose a state",names,index=names.index("Odisha") if "Odisha" in names else 0)
    row=states[states.State==chosen].iloc[0]
    st.subheader(chosen)
    st.write(f"**Evidence status:** {row['Map_Category']}")
    st.write(row["Evidence_Note"])
    sd=docs[docs.State==chosen]
    st.markdown(f"**{len(sd)} identified document records**")
    for _,d in sd.iterrows():
        with st.expander(f"{d['Document_ID']} · {d['Document_Title']}"):
            st.write(f"Status: {d['Document_Status']}")
            st.write(f"Type: {d['Instrument_Type']}")
            url=d["PDF_URL"] or d["Official_Source_URL"]
            if url: st.markdown(f"[Open source document]({url})")
            cd=coding[coding.Document_ID==d["Document_ID"]]
            if not cd.empty:
                cr=cd.iloc[0]
                cols=[("Social development","Social_Development_Score_0_4","Social_Evidence_Note"),("Economic growth","Economic_Growth_Score_0_4","Economic_Evidence_Note"),("Safety & governance","Safety_Governance_Score_0_4","Governance_Evidence_Note"),("Research & innovation","Research_Innovation_Score_0_4","Research_Evidence_Note")]
                for label,score,note in cols:
                    value=cr.get(score,"")
                    if value!="": st.markdown(f"**{label}: {value}/4** — {cr.get(note,'')}")
                st.caption(f"Coding status: {cr.get('Coding_Status','')}")

elif page=="Policy comparison":
    st.subheader("Four-dimensional document comparison")
    scorecols=["Social_Development_Score_0_4","Economic_Growth_Score_0_4","Safety_Governance_Score_0_4","Research_Innovation_Score_0_4"]
    scored=coding.copy()
    for col in scorecols: scored[col]=pd.to_numeric(scored[col],errors="coerce")
    scored=scored[scored[scorecols].notna().all(axis=1)]
    st.caption("Each row is a document, not a state average. Drafts and broader instruments remain identified by their document status.")
    if not scored.empty:
        labels=dict(zip(scorecols,["Social development","Economic growth","Safety & governance","Research & innovation"]))
        long=scored.melt(id_vars=["Document_ID","State","Document_Title","Document_Status"],value_vars=scorecols,var_name="Dimension",value_name="Score")
        long["Dimension"]=long.Dimension.map(labels)
        fig=px.density_heatmap(long,x="Dimension",y="Document_ID",z="Score",text_auto=True,color_continuous_scale="Blues",hover_data=["State","Document_Title","Document_Status"])
        fig.update_layout(height=max(500,26*scored.shape[0]),xaxis_title="",yaxis_title="Document ID")
        st.plotly_chart(fig,use_container_width=True)
        st.dataframe(scored[["Document_ID","State","Document_Title","Document_Status"]+scorecols],hide_index=True,use_container_width=True)
    else: st.info("No fully scored documents are available yet.")

elif page=="Document inventory":
    st.subheader("Document inventory")
    states_filter=st.multiselect("Filter states",sorted(docs.State.unique()))
    view=docs[docs.State.isin(states_filter)] if states_filter else docs
    st.dataframe(view,use_container_width=True,hide_index=True)
    st.download_button("Download document inventory CSV",view.to_csv(index=False).encode("utf-8"),"document_inventory.csv","text/csv")
    st.download_button("Download corpus disposition CSV",disposition.to_csv(index=False).encode("utf-8"),"corpus_disposition.csv","text/csv")

else:
    st.subheader("Research design and coding protocol")
    st.markdown("""
**Scope.** 28 Indian states; English-language policy and governance documents from 2020–2026. This first release is an inventory and evidence map, not an exhaustive legal register.

**Unit of analysis.** Document-and-state. Each document is coded separately; scores are not averaged across a state's documents.

**Four dimensions.** Social development; economic growth; safety and governance; research and innovation.

**Scale.** 0 = no identifiable emphasis after reviewing relevant text; 1 = limited/incidental; 2 = moderate; 3 = strong; 4 = central policy priority. Missing or unverified evidence remains blank, never zero.

**Implementation strength.** Rhetorical only; proposed action; assigned responsibility; funded commitment; operational/implemented.

**Interpretive safeguards.** Keyword frequency is not treated as substantive emphasis. Drafts are labelled as drafts. Policy commitments are not equated with implementation outcomes. Map categories indicate evidence status, not policy quality, state readiness or citizen outcomes.

**Known limitations.** The initial corpus is English-only and primary-source verification varies. Some states have only contextual records or unresolved source gaps. All numeric scores are provisional pending researcher review.
""")
    st.markdown("**Boundary data:** [India states 2019 GeoJSON](https://github.com/india-in-data/india-states-2019), used for visualisation only.")
st.divider()
st.caption("India State AI Policy Atlas · Research prototype · Version 0.1 · Dataset build: 27 December 2026")
