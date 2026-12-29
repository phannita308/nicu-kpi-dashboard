import streamlit as st
from PIL import Image
st.set_page_config(
    page_title="NICU KPI Dashboard",
    page_icon="👶",
    layout="wide"
)
# โหลดรูป
logo = Image.open("images/logo.png")
baby = Image.open("images/baby.png")
# ------------------------
# CSS
# ------------------------
from PIL import Image
st.markdown("""
<style>

.main{
    background:#f4f8fc;
}

.header{
    background:linear-gradient(90deg,#1565C0,#42A5F5);
    color:white;
    padding:20px;
    border-radius:15px;
}

.card{
    background:white;
    padding:20px;
    border-radius:15px;
    box-shadow:0px 2px 8px rgba(0,0,0,0.1);
    text-align:center;
}

.big{
    font-size:42px;
    font-weight:bold;
    color:#1565C0;
}

.small{
    font-size:18px;
    color:gray;
}

</style>
""", unsafe_allow_html=True)

# ------------------------
# Header
# ------------------------

left, center, right = st.columns([1,5,2])

with left:
    st.image(logo, width=120)

with center:

    st.markdown("""
    <div style='padding-top:15px'>
    <h1 style='color:#1565C0;margin-bottom:0'>
    NICU KPI DIGITAL DASHBOARD
    </h1>

    <h3 style='margin-top:5px;color:#555'>
    NICU โรงพยาบาลท่าศาลา
    </h3>

    <h4 style='color:#888'>
    ปีงบประมาณ 2570
    </h4>
    </div>
    """,
    unsafe_allow_html=True)

with right:
    st.image(baby, width=220)

st.markdown("""
<div class="header">
<h1>👶 NICU KPI DIGITAL DASHBOARD</h1>
<h3>NICU โรงพยาบาลท่าศาลา | ปีงบประมาณ 2570</h3>
</div>
""", unsafe_allow_html=True)

<h3>NICU โรงพยาบาลท่าศาลา | ปีงบประมาณ 2570</h3>

</div>
""", unsafe_allow_html=True)

st.write("")

# ------------------------
# Filter
# ------------------------

col1,col2,col3,col4=st.columns(4)

with col1:
    st.selectbox(
        "ปีงบประมาณ",
        ["2570"]
    )

with col2:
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

with col3:
    st.selectbox(
        "ตัวชี้วัด",
        [
            "ทั้งหมด"
        ]
    )

with col4:
    st.date_input("ช่วงวันที่")

st.divider()

# ------------------------
# KPI Cards
# ------------------------

c1,c2,c3,c4=st.columns(4)

with c1:
    st.markdown("""
<div class="card">
<div class="big">10</div>
<div class="small">KPI ทั้งหมด</div>
</div>
""",unsafe_allow_html=True)

with c2:
    st.markdown("""
<div class="card">
<div class="big" style="color:green;">7</div>
<div class="small">ผ่านเป้าหมาย</div>
</div>
""",unsafe_allow_html=True)

with c3:
    st.markdown("""
<div class="card">
<div class="big" style="color:orange;">2</div>
<div class="small">เฝ้าระวัง</div>
</div>
""",unsafe_allow_html=True)

with c4:
    st.markdown("""
<div class="card">
<div class="big" style="color:red;">1</div>
<div class="small">ไม่ผ่าน</div>
</div>
""",unsafe_allow_html=True)

st.divider()

st.info("ขั้นต่อไปเราจะเชื่อม Google Sheets และสร้างกราฟอัตโนมัติ")
