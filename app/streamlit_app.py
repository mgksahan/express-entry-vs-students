
import pandas as pd
import streamlit as st
from pathlib import Path

st.set_page_config(page_title="Express Entry Dashboard (Sample)", layout="wide")
st.title("Express Entry — CRS & Invitations (Sample)")

data_path = Path("data/processed/express_entry_rounds.csv")
if not data_path.exists():
    st.warning("Run `python src/01_clean_express_entry.py` first to create processed data.")
else:
    df = pd.read_csv(data_path, parse_dates=["date"]).sort_values("date")
    round_types = st.multiselect("Round types", options=sorted(df["round_type"].unique()), default=list(df["round_type"].unique()))
    df_f = df[df["round_type"].isin(round_types)]
    st.line_chart(df_f.set_index("date")[["crs_min"]])
    st.bar_chart(df_f.set_index("date")[["invitations_issued"]])
