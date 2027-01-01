import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import plotly.express as px
from PIL import Image
import os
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
# ==========================================
# LOAD KPI FROM EXCEL
# ==========================================

# ==========================
# อ่านข้อมูลจาก Excel
# ==========================
from openpyxl import load_workbook

wb = load_workbook(
    "ตัวชี้วัดคุณภาพการพยาบาลผู้ป่วยหนัก(NICU) (2)(1).xlsx",
    data_only=True
)
ws = wb["  ตัวชี้วัดหน่วยงานSPปีงบ70"]

records = []

for row in ws.iter_rows(min_row=3, max_col=16, values_only=True):

    if row[0] is None:
        continue

    records.append({
        "KPI": row[0],
        "Target": row[1],
        "Result": row[15]
    })

df = pd.DataFrame(records)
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

a,b,c,d = st.columns(4)

total_kpi = len(df)
pass_kpi = (df["Actual"] >= df["Target"]).sum()
warning_kpi = (
    ((df["Actual"] >= df["Target"]*0.8) &
     (df["Actual"] < df["Target"]))
).sum()
fail_kpi = (df["Actual"] < df["Target"]*0.8).sum()

with a:
    st.markdown(f"""
    ...
    {total_kpi}
    ...
    """, unsafe_allow_html=True)

with b:
    st.markdown(f"""
    <div class="kcard">

        <div style="font-size:55px;">✅</div>

        <div class="knum" style="color:#2E7D32;">
            {pass_kpi}
        </div>

        <div class="ktitle">
            ผ่านเป้าหมาย
        </div>

        <div class="ksub">
            70%
        </div>

    </div>
    """, unsafe_allow_html=True)
with c:
    st.markdown(f"""
    ...
    {warning_kpi}
    ...
    """, unsafe_allow_html=True)

with d:
    st.markdown(f"""
    ...
    {fail_kpi}
    ...
    """, unsafe_allow_html=True)

<div class="kcard">

<div style="font-size:55px;">✅</div>

<div class="knum" style="color:#2E7D32;">{{pass_kpi}}</div>

<div class="ktitle">

ผ่านเป้าหมาย

</div>

<div class="ksub">

70%

</div>

</div>

""",unsafe_allow_html=True)

with c:

    st.markdown(f"""

<div class="kcard">

<div style="font-size:55px;">⚠️</div>

<div class="knum" style="color:#F9A825;">{{warning_kpi}}</div>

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

<div class="knum" style="color:#D32F2F;">{{fail_kpi}}</div>

<div class="ktitle">

ไม่ผ่าน

</div>

<div class="ksub">

10%

</div>

</div>

""",unsafe_allow_html=True)

st.markdown("<br>",unsafe_allow_html=True)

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
# ใช้ข้อมูลที่อ่านจาก Excel
df = df.rename(columns={
    "KPI": "ตัวชี้วัด",
    "Result": "Actual"
})

# แปลงเป็นตัวเลข
df["Target"] = pd.to_numeric(df["Target"], errors="coerce")
df["Actual"] = pd.to_numeric(df["Actual"], errors="coerce")

# ลบข้อมูลว่าง
df = df.dropna(subset=["ตัวชี้วัด"])

# ถ้า Target หรือ Actual ว่างให้เป็น 0
df["Target"] = df["Target"].fillna(0)
df["Actual"] = df["Actual"].fillna(0)
total_kpi = len(df)
pass_count = (df["Actual"] >= df["Target"]).sum()

warning_count = (
    (df["Actual"] >= df["Target"] * 0.8)
    & (df["Actual"] < df["Target"])
).sum()

fail_count = (df["Actual"] < df["Target"] * 0.8).sum()

pass_count = (df["Actual"] >= df["Target"]).sum()

warning_count = (
    (df["Actual"] >= df["Target"] * 0.8)
    & (df["Actual"] < df["Target"])
).sum()

fail_count = (df["Actual"] < df["Target"] * 0.8).sum()
# ---------------------------------
# GRAPH
# ---------------------------------

import plotly.express as px

st.subheader("📊 ผลการดำเนินงาน KPI")
total_kpi = len(df)

pass_count = (df["Actual"] >= df["Target"]).sum()

warning_count = (
    (df["Actual"] >= df["Target"] * 0.8) &
    (df["Actual"] < df["Target"])
).sum()

fail_count = (df["Actual"] < df["Target"] * 0.8).sum()
fig = px.bar(

df,

x="ตัวชี้วัด",

y=["Target","Actual"],

barmode="group",

text_auto=True,

height=500,

color_discrete_sequence=["#90CAF9","#1565C0"]

)

fig.update_layout(

plot_bgcolor="white",

paper_bgcolor="white",

font_size=16,

legend_title="",

xaxis_title="",

yaxis_title="ค่า KPI"

)

st.plotly_chart(fig,use_container_width=True)

st.divider()

# ---------------------------------
# TABLE
# ---------------------------------

st.subheader("📋 ตารางข้อมูล KPI")

st.dataframe(

df,

use_container_width=True,

hide_index=True

)

st.success("Dashboard Version 3.0")
st.divider()

st.subheader("📈 สรุปผล KPI")

left,right = st.columns(2)

with left:

    pie = px.pie(

        names=["ผ่าน","เฝ้าระวัง","ไม่ผ่าน"],

        values=[pass_count, warning_count, fail_count],

        hole=0.55,

        color=["ผ่าน","เฝ้าระวัง","ไม่ผ่าน"],

        color_discrete_map={

            "ผ่าน":"#2E7D32",

            "เฝ้าระวัง":"#F9A825",

            "ไม่ผ่าน":"#E53935"

        }

    )

    pie.update_layout(

        showlegend=True,

        title="สัดส่วน KPI"

    )

    st.plotly_chart(pie,use_container_width=True)

with right:

    import plotly.graph_objects as go

    fig = go.Figure(go.Indicator(

        mode="gauge+number",

        value=70,

        title={'text':"KPI Achievement (%)"},

        gauge={

            'axis':{'range':[0,100]},

            'bar':{'color':"#1565C0"},

            'steps':[

                {'range':[0,50],'color':'#FDECEC'},

                {'range':[50,80],'color':'#FFF8E1'},

                {'range':[80,100],'color':'#E8F5E9'}

            ]

        }

    ))

    fig.update_layout(height=420)

    st.plotly_chart(fig,use_container_width=True)
# ======================================
# MONTHLY TREND
# ======================================

st.divider()

st.subheader("📈 แนวโน้ม KPI รายเดือน")

trend = pd.DataFrame({

"เดือน":[
"ต.ค.","พ.ย.","ธ.ค.","ม.ค.","ก.พ.","มี.ค.",
"เม.ย.","พ.ค.","มิ.ย.","ก.ค.","ส.ค.","ก.ย."
],

"ผ่านเป้าหมาย":[
6,7,7,8,8,8,9,9,8,9,10,10
],

"เฝ้าระวัง":[
3,2,2,2,1,1,1,1,2,1,0,0
],

"ไม่ผ่าน":[
1,1,1,0,1,1,0,0,0,0,0,0
]

})

fig = px.line(

trend,

x="เดือน",

y=["ผ่านเป้าหมาย","เฝ้าระวัง","ไม่ผ่าน"],

markers=True,

line_shape="spline"

)

fig.update_layout(

height=500,

plot_bgcolor="white",

paper_bgcolor="white",

legend_title="",

xaxis_title="",

yaxis_title="จำนวน KPI"

)

st.plotly_chart(fig,use_container_width=True)
# ======================================
# KPI STATUS
# ======================================

st.divider()

st.subheader("🟢 สถานะตัวชี้วัด")

status=[]

for i in range(len(df)):

    target=df.loc[i,"Target"]

    actual=df.loc[i,"Actual"]

    if actual>=target:

        status.append("🟢 ผ่าน")

    elif actual>=target*0.8:

        status.append("🟡 เฝ้าระวัง")

    else:

        status.append("🔴 ไม่ผ่าน")

df["สถานะ"]=status

st.dataframe(

df,

use_container_width=True,

hide_index=True

)
# =====================================================
# KPI SCOREBOARD
# =====================================================

st.divider()

st.subheader("🎯 KPI Scoreboard")

score = df.copy()

score["ร้อยละ"] = score.apply(
    lambda x: 100 if x["Target"] == 0 else round(x["Actual"] / x["Target"] * 100, 1),
    axis=1
)
for i, row in score.iterrows():

    st.markdown(f"### {row['ตัวชี้วัด']}")

    percent = min(float(row["ร้อยละ"]) / 100, 1.0)

    if row["ร้อยละ"] >= 100:
        st.success(f"ผ่านเป้าหมาย ({row['ร้อยละ']}%)")

    elif row["ร้อยละ"] >= 80:
        st.warning(f"เฝ้าระวัง ({row['ร้อยละ']}%)")

    else:
        st.error(f"ไม่ผ่าน ({row['ร้อยละ']}%)")

    st.progress(percent)
        # =====================================================
# TOP KPI
# =====================================================

st.divider()

st.subheader("🏆 อันดับ KPI")

rank = score.sort_values("ร้อยละ", ascending=False)

rank.index = range(1, len(rank)+1)

st.dataframe(

rank,

use_container_width=True

)
# =====================================================
# SUMMARY
# =====================================================

st.divider()

st.subheader("📋 Executive Summary")

pass_kpi = len(score[score["ร้อยละ"] >= 100])
warn_kpi = len(score[(score["ร้อยละ"] >= 80) & (score["ร้อยละ"] < 100)])
fail_kpi = len(score[score["ร้อยละ"] < 80])

st.info(f"""
### ผลการติดตาม KPI

- KPI ทั้งหมด : **{len(score)} ตัว**
- ผ่านเป้าหมาย : **{pass_kpi} ตัว**
- เฝ้าระวัง : **{warn_kpi} ตัว**
- ไม่ผ่าน : **{fail_kpi} ตัว**

**ผลการดำเนินงานโดยรวมอยู่ในเกณฑ์ดี**
""")
# ==========================================================
# KPI Gauge Dashboard
# ==========================================================

import plotly.graph_objects as go

st.divider()
st.subheader("🎯 KPI Dashboard")

cols = st.columns(2)

for i, row in df.iterrows():

    percent = 100 if row["Target"] == 0 else (row["Actual"] / row["Target"]) * 100
    percent = max(0, min(percent, 100))

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=percent,
        number={"suffix": "%"},
        title={"text": row["ตัวชี้วัด"]},
        gauge={
            "axis": {"range": [0, 100]},
            "bar": {"color": "#1565C0"},
            "steps": [
                {"range": [0, 79], "color": "#FDECEC"},
                {"range": [80, 99], "color": "#FFF8E1"},
                {"range": [99, 100], "color": "#E8F5E9"},
            ],
        },
    ))

    fig.update_layout(
        height=300,
        margin=dict(l=20, r=20, t=50, b=20)
    )

    with cols[i % 2]:
        st.plotly_chart(fig, use_container_width=True)
