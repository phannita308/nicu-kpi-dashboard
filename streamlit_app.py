import streamlit as st
from PIL import Image

# ==========================================
# PAGE CONFIG
# ==========================================
st.set_page_config(
    page_title="NICU KPI Dashboard",
    page_icon="👶",
    layout="wide"
)

# ==========================================
# LOAD IMAGE
# ==========================================
logo = Image.open("โลโก้ รพ ใหม่.jpg")
baby = Image.open("Kawaii NICU KPI Dashboard Baby.png")

# ==========================================
# CSS
# ==========================================
st.markdown("""
<style>

/* -------- Background -------- */

.stApp{
    background:#F4F9FF;
}

/* -------- Header -------- */

.header{
    background:white;
    padding:25px;
    border-radius:25px;
    box-shadow:0px 10px 30px rgba(0,0,0,.08);
    margin-bottom:20px;
}

/* -------- KPI Card -------- */

.card{
    background:white;
    border-radius:20px;
    padding:25px;
    text-align:center;
    box-shadow:0 8px 25px rgba(0,0,0,.08);
    transition:0.3s;
}

.card:hover{
    transform:translateY(-5px);
    box-shadow:0 15px 35px rgba(0,0,0,.15);
}

.big{
    font-size:48px;
    font-weight:700;
    color:#1565C0;
}

.small{
    color:#666;
    font-size:18px;
}

/* -------- Image -------- */

img{
    border-radius:20px;
    box-shadow:0 10px 30px rgba(0,0,0,.15);
}

/* -------- Select Box -------- */

div[data-baseweb="select"] > div{
    border-radius:12px;
}

div[data-baseweb="input"] > div{
    border-radius:12px;
}

/* -------- Divider -------- */

hr{
    margin-top:25px;
    margin-bottom:25px;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# HEADER
# ==========================================

left, center, right = st.columns([1.2,4,2.2])

with left:
    st.image(logo, width=190)

with center:

    st.markdown("""
    <div class="header">

    <h1 style="
    color:#0D47A1;
    font-size:56px;
    margin-bottom:10px;
    ">
    NICU KPI DIGITAL DASHBOARD
    </h1>

    <h3 style="color:#444;">
    NICU โรงพยาบาลท่าศาลา
    </h3>

    <h4 style="color:#888;">
    ปีงบประมาณ 2570
    </h4>

    </div>
    """, unsafe_allow_html=True)

with right:
    st.image(baby, width=470)

st.divider()

# ==========================================
# FILTER
# ==========================================

c1,c2,c3,c4 = st.columns(4)

with c1:
    st.selectbox(
        "📅 ปีงบประมาณ",
        ["2570"]
    )

with c2:
    st.selectbox(
        "📆 เดือน",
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

with c3:
    st.selectbox(
        "📊 ตัวชี้วัด",
        [
            "ทั้งหมด"
        ]
    )

with c4:
    st.date_input("🗓 ช่วงวันที่")

st.divider()

# ==========================================
# KPI CARD
# ==========================================

k1,k2,k3,k4 = st.columns(4)

with k1:

    st.markdown("""
    <div class="card">

    <div class="big">
    10
    </div>

    <div class="small">
    KPI ทั้งหมด
    </div>

    </div>
    """, unsafe_allow_html=True)

with k2:

    st.markdown("""
    <div class="card">

    <div class="big" style="color:#2E7D32;">
    7
    </div>

    <div class="small">
    ✅ ผ่านเป้าหมาย
    </div>

    </div>
    """, unsafe_allow_html=True)

with k3:

    st.markdown("""
    <div class="card">

    <div class="big" style="color:#FB8C00;">
    2
    </div>

    <div class="small">
    ⚠️ เฝ้าระวัง
    </div>

    </div>
    """, unsafe_allow_html=True)

with k4:

    st.markdown("""
    <div class="card">

    <div class="big" style="color:#D32F2F;">
    1
    </div>

    <div class="small">
    ❌ ไม่ผ่าน
    </div>

    </div>
    """, unsafe_allow_html=True)

st.divider()

st.success("✅ Dashboard พร้อมเชื่อม Google Sheets และสร้างกราฟอัตโนมัติ")
