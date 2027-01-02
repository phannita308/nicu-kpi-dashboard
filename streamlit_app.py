import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="NICU KPI Dashboard",
    layout="wide"
)

# Google Sheet CSV URL
sheet_url = "https://docs.google.com/spreadsheets/d/1bBRdstf9-KxmSuBSYMUP8m3LgIEWkf2CEXBwJUGtQ7w/export?format=csv&gid=718921695"

# อ่านข้อมูล
df = pd.read_csv(sheet_url, header=1)
st.title("NICU KPI Dashboard")

# แสดงชื่อคอลัมน์
st.write(df.columns)

# แสดงข้อมูลทั้งหมด
st.dataframe(df)
