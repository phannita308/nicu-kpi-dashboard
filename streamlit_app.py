import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from PIL import Image

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="NICU KPI Dashboard",
    page_icon="👶",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# THEME COLOR
# ==========================================

PRIMARY="#1565C0"
SUCCESS="#43A047"
WARNING="#F9A825"
DANGER="#E53935"
LIGHT="#EEF6FF"
WHITE="#FFFFFF"

# ==========================================
# IMAGE
# ==========================================

logo=Image.open("โลโก้ รพ ใหม่.jpg")
baby=Image.open("Kawaii NICU KPI Dashboard Baby.png")

# ==========================================
# SAMPLE DATA
# ==========================================

kpi=pd.DataFrame({

"KPI":[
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

"Target":[
95,
0,
90,
5,
2,
0,
3,
0,
0,
2
],

"Actual":[
97,
0,
94,
4,
1,
0,
2,
0,
0,
1
]

})

# ==========================================
# CSS
# ==========================================

st.markdown("""

<style>

/*********************
BACKGROUND
*********************/

.stApp{

background:#EEF5FF;

}

/*********************
SIDEBAR
*********************/

section[data-testid="stSidebar"]{

background:#1565C0;

}

section[data-testid="stSidebar"] *{

color:white;

}

/*********************
HEADER
*********************/

.header{

background:white;

border-radius:25px;

padding:25px;

box-shadow:0px 10px 30px rgba(0,0,0,.08);

}

/*********************
CARD
*********************/

.card{

background:white;

border-radius:20px;

padding:25px;

box-shadow:0px 10px 25px rgba(0,0,0,.08);

transition:0.3s;

}

.card:hover{

transform:translateY(-5px);

box-shadow:0px 18px 35px rgba(0,0,0,.15);

}

.big{

font-size:54px;

font-weight:bold;

}

.small{

font-size:18px;

color:#666;

}

/*********************
IMAGE
*********************/

img{

border-radius:20px;

box-shadow:0px 10px 25px rgba(0,0,0,.15);

}

</style>

""",unsafe_allow_html=True)
