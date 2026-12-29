import streamlit as st
import pandas as pd
from PIL import Image

# ---------------------------------
# Page
# ---------------------------------
st.set_page_config(
    page_title="NICU KPI Dashboard",
    page_icon="👶",
    layout="wide"
)

# ---------------------------------
# Theme
# ---------------------------------
st.markdown("""
<style>

.stApp{
    background:#EEF6FF;
}

[data-testid="stSidebar"]{
    background:#1565C0;
}

[data-testid="stSidebar"] *{
    color:white;
}

.header{
    background:white;
    border-radius:20px;
    padding:25px;
    box-shadow:0px 5px 18px rgba(0,0,0,.10);
}

.card{
    background:white;
    border-radius:18px;
    padding:20px;
    text-align:center;
    box-shadow:0px 5px 15px rgba(0,0,0,.08);
}

.big{
    font-size:42px;
    font-weight:bold;
}

.small{
    color:#666;
    font-size:18px;
}

</style>
""", unsafe_allow_html=True)

# ---------------------------------
# Load Images
# ---------------------------------

try:
    logo = Image.open("โลโก้ รพ ใหม่.jpg")
except:
    logo = None

try:
    baby = Image.open("Kawaii NICU KPI Dashboard Baby.png")
except:
    baby = None

# ---------------------------------
# Sidebar
# ---------------------------------

st.sidebar.title("🏥 NICU Dashboard")

menu = st.sidebar.radio(
    "เมนู",
    [
        "Dashboard",
        "KPI",
        "Trend",
        "Report"
    ]
)

# ---------------------------------
# Header
# ---------------------------------

left, center, right = st.columns([1,4,2])

with left:
    if logo:
        st.image(logo, width=150)

with center:

    st.markdown("""
    <div class="header">

    <h1 style="color:#1565C0;">
    👶 NICU KPI DIGITAL DASHBOARD
    </h1>

    <h3>
    โรงพยาบาลท่าศาลา
    </h3>

    <h4 style="color:gray;">
    ปีงบประมาณ 2570
    </h4>

    </div>
    """, unsafe_allow_html=True)

with right:

    if baby:
        st.image(baby, width=320)

st.markdown("<br>",unsafe_allow_html=True)

# ===========================
# KPI CARD STYLE
# ===========================

css="""
<style>

.kcard{

background:white;

padding:20px;

border-radius:18px;

box-shadow:0 8px 18px rgba(0,0,0,.08);

text-align:center;

transition:.25s;

}

.kcard:hover{

transform:translateY(-4px);

}

.knum{

font-size:52px;

font-weight:bold;

}

.ktitle{

font-size:22px;

font-weight:700;

margin-top:10px;

}

.ksub{

color:gray;

font-size:16px;

}

</style>
"""

st.markdown(css,unsafe_allow_html=True)

a,b,c,d=st.columns(4)

with a:

    st.markdown(f"""

<div class="kcard">

<div style="font-size:55px;">📋</div>

<div class="knum" style="color:#1565C0;">10</div>

<div class="ktitle">

KPI ทั้งหมด

</div>

<div class="ksub">

ตัวชี้วัดทั้งหมด

</div>

</div>

""",unsafe_allow_html=True)

with b:

    st.markdown("""

<div class="kcard">

<div style="font-size:55px;">✅</div>

<div class="knum" style="color:#2E7D32;">7</div>

<div class="ktitle">

ผ่านเป้าหมาย

</div>

<div class="ksub">

70%

</div>

</div>

""",unsafe_allow_html=True)

with c:

    st.markdown("""

<div class="kcard">

<div style="font-size:55px;">⚠️</div>

<div class="knum" style="color:#F9A825;">2</div>

<div class="ktitle">

เฝ้าระวัง

</div>

<div class="ksub">

20%

</div>

</div>

""",unsafe_allow_html=True)

with d:

    st.markdown("""

<div class="kcard">

<div style="font-size:55px;">❌</div>

<div class="knum" style="color:#D32F2F;">1</div>

<div class="ktitle">

ไม่ผ่าน

</div>

<div class="ksub">

10%

</div>

</div>

""",unsafe_allow_html=True)

st.markdown("<br>",unsafe_allow_html=True)

# ---------------------------------
# Filter st.markdown("<br>", unsafe_allow_html=True)

c1,c2,c3,c4 = st.columns(4)

cards = [
("📋","KPI ทั้งหมด","10","#1976D2"),
("✅","ผ่านเป้าหมาย","7","#2E7D32"),
("⚠️","เฝ้าระวัง","2","#F9A825"),
("❌","ไม่ผ่าน","1","#E53935")
]

cols=[c1,c2,c3,c4]

for col,(icon,title,value,color) in zip(cols,cards):

    with col:

        st.markdown(f"""
        <div style="
        background:white;
        border-radius:22px;
        padding:25px;
        text-align:center;
        box-shadow:0 10px 25px rgba(0,0,0,.08);
        border-top:8px solid {color};
        ">

        <div style="font-size:52px">
        {icon}
        </div>

        <div style="
        font-size:54px;
        color:{color};
        font-weight:bold;
        ">
        {value}
        </div>

        <div style="
        font-size:24px;
        font-weight:bold;
        ">
        {title}
        </div>

        </div>
        """,unsafe_allow_html=True)
# ---------------------------------

f1, f2, f3 = st.columns(3)

with f1:
    st.selectbox(
        "ปีงบประมาณ",
        ["2570"]
    )

with f2:
    st.selectbox(
        "เดือน",
        [
            "ทั้งหมด",
            "ต.ค.",
            "พ.ย.",
            "ธ.ค.",
            "ม.ค.",
            "ก.พ.",
            "มี.ค.",
            "เม.ย.",
            "พ.ค.",
            "มิ.ย.",
            "ก.ค.",
            "ส.ค.",
            "ก.ย."
        ]
    )

with f3:
    st.selectbox(
        "ตัวชี้วัด",
        ["ทั้งหมด"]
    )

st.divider()

# ---------------------------------
# KPI Cards
# ---------------------------------

c1,c2,c3,c4 = st.columns(4)

with c1:
    st.metric("KPI ทั้งหมด",10)

with c2:
    st.metric("ผ่านเป้าหมาย",7)

with c3:
    st.metric("เฝ้าระวัง",2)

with c4:
    st.metric("ไม่ผ่าน",1)

st.divider()

# ---------------------------------
# Data
# ---------------------------------

df = pd.DataFrame({
    "ตัวชี้วัด":[
        "Productivity",
        "Complaint",
        "Satisfaction",
        "Hypothermia",
        "Mortality",
        "Medication Error",
        "Refer Out",
        "Pressure Injury",
        "Identify Error",
        "Pneumothorax"
    ],
    "ค่า":[97,0,94,4,1,0,2,0,0,1]
})

st.subheader("📋 ข้อมูล KPI")

st.dataframe(df, use_container_width=True)

st.success("Dashboard Version 2.0")
