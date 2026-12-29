import streamlit as st
from PIL import Image

# -----------------------------
# Page
# -----------------------------
st.set_page_config(
    page_title="NICU KPI Dashboard",
    page_icon="👶",
    layout="wide"
)

# -----------------------------
# Images
# -----------------------------
logo = Image.open("โลโก้ รพ ใหม่.jpg")
baby = Image.open("Kawaii NICU KPI Dashboard Baby.png")

# -----------------------------
# CSS
# -----------------------------
st.markdown("""
<style>
img{
    border-radius:20px;
    box-shadow:0 10px 30px rgba(0,0,0,.18);
}
.main{
    background:linear-gradient(180deg,#eef7ff,#ffffff);
}
}

.card{
    background:white;
    padding:20px;
    border-radius:15px;
    box-shadow:0px 3px 8px rgba(0,0,0,0.12);
    text-align:center;
}

.big{
    font-size:40px;
    font-weight:bold;
    color:#1565C0;
}

.small{
    color:gray;
    font-size:18px;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# Header
# -----------------------------

left, center, right = st.columns([1,5,2])

with left:
    st.image(logo, width=170)

with center:

    st.markdown("""
    <div style="padding-top:20px">

   <h1 style="
color:#0D47A1;
font-size:54px;
font-weight:800;
margin-bottom:0;">
    NICU KPI DIGITAL DASHBOARD
    </h1>

    <h3 style="color:#555;margin-top:5px;">
    NICU โรงพยาบาลท่าศาลา
    </h3>

    <h4 style="color:#888;">
    ปีงบประมาณ 2570
    </h4>

    </div>
    """, unsafe_allow_html=True)

with right:
    st.image(baby, use_container_width=True)

st.divider()

# -----------------------------
# Filters
# -----------------------------

c1,c2,c3,c4 = st.columns(4)

with c1:
    st.selectbox(
        "ปีงบประมาณ",
        ["2570"]
    )

with c2:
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

with c3:
    st.selectbox(
        "ตัวชี้วัด",
        ["ทั้งหมด"]
    )

with c4:
    st.date_input("ช่วงวันที่")

st.divider()

# -----------------------------
# KPI Cards
# -----------------------------

k1,k2,k3,k4 = st.columns(4)

with k1:
    st.markdown("""
    <div class="card">
    <div class="big">10</div>
    <div class="small">KPI ทั้งหมด</div>
    </div>
    """, unsafe_allow_html=True)

with k2:
    st.markdown("""
    <div class="card">
    <div class="big" style="color:green;">7</div>
    <div class="small">ผ่านเป้าหมาย</div>
    </div>
    """, unsafe_allow_html=True)

with k3:
    st.markdown("""
    <div class="card">
    <div class="big" style="color:orange;">2</div>
    <div class="small">เฝ้าระวัง</div>
    </div>
    """, unsafe_allow_html=True)

with k4:
    st.markdown("""
    <div class="card">
    <div class="big" style="color:red;">1</div>
    <div class="small">ไม่ผ่าน</div>
    </div>
    """, unsafe_allow_html=True)

st.divider()

st.info("ขั้นตอนต่อไปจะเชื่อม Google Sheets และสร้างกราฟอัตโนมัติ")
