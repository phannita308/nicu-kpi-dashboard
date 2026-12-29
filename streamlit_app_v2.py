import streamlit as st
import pandas as pd
import plotly.express as px

# -----------------------------
# ตั้งค่าหน้าเว็บ
# -----------------------------
st.set_page_config(
    page_title="NICU KPI Dashboard",
    page_icon="👶",
    layout="wide",
    initial_sidebar_state="expanded"
) st.markdown("""
<style>

.stApp{
    background:#F5F9FC;
}

.block-container{
    padding-top:1rem;
}

.title{
    font-size:38px;
    font-weight:bold;
    color:#1565C0;
}

.subtitle{
    color:#666;
    font-size:18px;
}

.card{

background:white;

padding:20px;

border-radius:15px;

box-shadow:0px 2px 12px rgba(0,0,0,0.08);

text-align:center;

}

.number{

font-size:38px;

font-weight:bold;

}

.label{

font-size:18px;

color:gray;

}

</style>
""",unsafe_allow_html=True)
st.markdown("""

<div class="title">

💙 NICU KPI DIGITAL DASHBOARD

</div>

<div class="subtitle">

โรงพยาบาลท่าศาลา

</div>

<hr>

""",unsafe_allow_html=True)
with st.sidebar:

    st.title("👶 NICU")

    page = st.radio(

        "เมนู",

        [

            "🏠 Dashboard",

            "📊 Productivity",

            "👶 Quality",

            "📈 Trend",

            "📋 Reports"

        ]

    )
  c1,c2,c3,c4=st.columns(4)

cards=[

("10","KPI ทั้งหมด","#1565C0"),

("8","ผ่าน","green"),

("1","เฝ้าระวัง","orange"),

("1","ไม่ผ่าน","red")

]

for col,(num,text,color) in zip([c1,c2,c3,c4],cards):

    with col:

        st.markdown(f"""

<div class="card">

<div class="number" style="color:{color};">

{num}

</div>

<div class="label">

{text}

</div>

</div>

""",unsafe_allow_html=True)
