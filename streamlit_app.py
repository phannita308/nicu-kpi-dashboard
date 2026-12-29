import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="NICU KPI Dashboard",
    page_icon="👶",
    layout="wide"
)

st.title("👶 NICU KPI Dashboard")
st.subheader("โรงพยาบาลท่าศาลา")

st.divider()

col1,col2,col3,col4=st.columns(4)

col1.metric("KPI ทั้งหมด",10)
col2.metric("ผ่านเป้าหมาย",7)
col3.metric("เฝ้าระวัง",2)
col4.metric("ไม่ผ่าน",1)

st.divider()

df=pd.DataFrame({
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

st.dataframe(df,use_container_width=True)
