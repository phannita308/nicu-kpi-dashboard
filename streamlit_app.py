
import streamlit as st
import pandas as pd

# =====================================
# 1. PAGE CONFIG
# =====================================

st.set_page_config(
    page_title="NICU KPI Dashboard FY2570",
    page_icon="💙",
    layout="wide"
)

MONTHS = [
    "ต.ค. 2569", "พ.ย. 2569", "ธ.ค. 2569",
    "ม.ค. 2570", "ก.พ. 2570", "มี.ค. 2570",
    "เม.ย. 2570", "พ.ค. 2570", "มิ.ย. 2570",
    "ก.ค. 2570", "ส.ค. 2570", "ก.ย. 2570"
]

# =====================================
# 2. STYLE
# =====================================

st.markdown("""
<style>
.main {
    background-color: #F7FAFD;
}
h1 {
    color: #246B91;
}
h2, h3 {
    color: #397FA3;
}
[data-testid="stMetric"] {
    background-color: #FFFFFF;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #DCEAF2;
}
</style>
""", unsafe_allow_html=True)

# =====================================
# 3. HEADER
# =====================================

st.title("💙 NICU KPI DIGITAL DASHBOARD")
st.subheader("โรงพยาบาลท่าศาลา")
st.markdown("**ปีงบประมาณ 2570 | ตุลาคม 2569 – กันยายน 2570**")
st.divider()

# =====================================
# 4. INITIAL DATA
# =====================================

if "kpis" not in st.session_state:
    st.session_state.kpis = [
        {
            "name": "Exclusive Breastfeeding",
            "target": 80.0,
            "unit": "%",
            "direction": "≥"
        }
    ]

if "monthly_data" not in st.session_state:
    rows = []
    for kpi in st.session_state.kpis:
        for month in MONTHS:
            rows.append({
                "เดือน": month,
                "KPI": kpi["name"],
                "ผลการดำเนินงาน": None
            })

    st.session_state.monthly_data = pd.DataFrame(rows)

# =====================================
# 5. ADD NEW KPI
# =====================================

st.header("⚙️ จัดการตัวชี้วัด KPI")

with st.expander("➕ เพิ่มตัวชี้วัด KPI ใหม่", expanded=False):

    with st.form("add_kpi_form"):

        new_name = st.text_input("ชื่อตัวชี้วัด KPI")

        col1, col2, col3 = st.columns(3)

        with col1:
            new_target = st.number_input(
                "ค่าเป้าหมาย",
                value=80.0,
                step=1.0
            )

        with col2:
            new_unit = st.selectbox(
                "หน่วย",
                ["%", "ครั้ง", "ราย", "วัน", "คะแนน", "อื่นๆ"]
            )

        with col3:
            new_direction = st.selectbox(
                "เกณฑ์เป้าหมาย",
                ["≥", "≤"]
            )

        add_button = st.form_submit_button(
            "บันทึกตัวชี้วัดใหม่"
        )

        if add_button:

            if not new_name.strip():
                st.error("กรุณาระบุชื่อตัวชี้วัด")

            elif any(
                k["name"] == new_name.strip()
                for k in st.session_state.kpis
            ):
                st.warning("มีชื่อตัวชี้วัดนี้แล้ว")

            else:
                st.session_state.kpis.append({
                    "name": new_name.strip(),
                    "target": new_target,
                    "unit": new_unit,
                    "direction": new_direction
                })

                new_rows = pd.DataFrame([
                    {
                        "เดือน": month,
                        "KPI": new_name.strip(),
                        "ผลการดำเนินงาน": None
                    }
                    for month in MONTHS
                ])

                st.session_state.monthly_data = pd.concat(
                    [
                        st.session_state.monthly_data,
                        new_rows
                    ],
                    ignore_index=True
                )

                st.success("เพิ่ม KPI สำเร็จแล้ว")
                st.rerun()

# =====================================
# 6. EDIT KPI TARGET
# =====================================

with st.expander("✏️ แก้ไขเป้าหมายตัวชี้วัด"):

    kpi_names = [
        k["name"] for k in st.session_state.kpis
    ]

    selected_edit = st.selectbox(
        "เลือก KPI ที่ต้องการแก้ไข",
        kpi_names,
        key="edit_kpi"
    )

    current = next(
        k for k in st.session_state.kpis
        if k["name"] == selected_edit
    )

    with st.form("edit_target_form"):

        edit_target = st.number_input(
            "เป้าหมายใหม่",
            value=float(current["target"]),
            step=1.0
        )

        edit_unit = st.selectbox(
            "หน่วย",
            ["%", "ครั้ง", "ราย", "วัน", "คะแนน", "อื่นๆ"],
            index=["%", "ครั้ง", "ราย", "วัน", "คะแนน", "อื่นๆ"].index(
                current["unit"]
            )
        )

        edit_direction = st.selectbox(
            "เกณฑ์",
            ["≥", "≤"],
            index=["≥", "≤"].index(current["direction"])
        )

        save_target = st.form_submit_button(
            "บันทึกเป้าหมาย"
        )

        if save_target:
            current["target"] = edit_target
            current["unit"] = edit_unit
            current["direction"] = edit_direction
            st.success("แก้ไขเป้าหมายเรียบร้อย")
            st.rerun()

# =====================================
# 7. MONTHLY DATA ENTRY
# =====================================

st.divider()
st.header("📝 บันทึกผล KPI รายเดือน")

st.info(
    "กรอกผลการดำเนินงานในช่องตาราง "
    "สามารถแก้ไขตัวเลขของแต่ละเดือนได้"
)

edited_data = st.data_editor(
    st.session_state.monthly_data,
    use_container_width=True,
    hide_index=True,
    num_rows="fixed",
    key="monthly_editor",
    column_config={
        "เดือน": st.column_config.TextColumn(
            "เดือน",
            disabled=True
        ),
        "KPI": st.column_config.TextColumn(
            "ตัวชี้วัด",
            disabled=True
        ),
        "ผลการดำเนินงาน": st.column_config.NumberColumn(
            "ผลการดำเนินงาน",
            min_value=0.0,
            format="%.2f"
        )
    }
)

st.session_state.monthly_data = edited_data

# =====================================
# 8. CALCULATE KPI STATUS
# =====================================

master = pd.DataFrame(st.session_state.kpis)

result = edited_data.merge(
    master,
    left_on="KPI",
    right_on="name",
    how="left"
)

result["ผลการดำเนินงาน"] = pd.to_numeric(
    result["ผลการดำเนินงาน"],
    errors="coerce"
)

def get_status(row):

    value = row["ผลการดำเนินงาน"]

    if pd.isna(value):
        return "รอข้อมูล"

    if row["direction"] == "≥":
        return (
            "ผ่าน"
            if value >= row["target"]
            else "ไม่ผ่าน"
        )

    return (
        "ผ่าน"
        if value <= row["target"]
        else "ไม่ผ่าน"
    )

result["สถานะ"] = result.apply(
    get_status,
    axis=1
)

# =====================================
# 9. SELECT MONTH
# =====================================

st.divider()
st.header("📅 ภาพรวม KPI รายเดือน")

selected_month = st.selectbox(
    "เลือกเดือนที่ต้องการดู",
    MONTHS
)

monthly = result[
    result["เดือน"] == selected_month
].copy()

total = len(monthly)

passed = (
    monthly["สถานะ"] == "ผ่าน"
).sum()

failed = (
    monthly["สถานะ"] == "ไม่ผ่าน"
).sum()

pending = (
    monthly["สถานะ"] == "รอข้อมูล"
).sum()

# =====================================
# 10. KPI CARDS
# =====================================

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "KPI ทั้งหมด",
    total
)

c2.metric(
    "ผ่านเป้าหมาย",
    int(passed)
)

c3.metric(
    "ไม่ผ่านเป้าหมาย",
    int(failed)
)

c4.metric(
    "รอข้อมูล",
    int(pending)
)

if total > 0:
    completion = passed / total * 100
    st.progress(
        completion / 100,
        text=f"สัดส่วน KPI ที่ผ่านเป้าหมาย {completion:.1f}%"
    )

# =====================================
# 11. MONTHLY KPI TABLE
# =====================================

st.subheader(
    f"📋 รายงานผล KPI ประจำเดือน {selected_month}"
)

display = monthly[
    [
        "KPI",
        "ผลการดำเนินงาน",
        "target",
        "unit",
        "direction",
        "สถานะ"
    ]
].rename(
    columns={
        "target": "เป้าหมาย",
        "unit": "หน่วย",
        "direction": "เกณฑ์"
    }
)

st.dataframe(
    display,
    use_container_width=True,
    hide_index=True
)

# =====================================
# 12. TREND CHART
# =====================================

st.divider()
st.header("📈 KPI TREND รายเดือน")

selected_kpi = st.selectbox(
    "เลือกตัวชี้วัดที่ต้องการดูกราฟ",
    [k["name"] for k in st.session_state.kpis]
)

trend = result[
    result["KPI"] == selected_kpi
].copy()

trend = trend.set_index("เดือน").reindex(MONTHS)

target = next(
    k["target"]
    for k in st.session_state.kpis
    if k["name"] == selected_kpi
)

chart_data = pd.DataFrame(
    {
        "ผลการดำเนินงาน": trend["ผลการดำเนินงาน"],
        "เป้าหมาย": target
    },
    index=MONTHS
)

st.line_chart(
    chart_data,
    y=["ผลการดำเนินงาน", "เป้าหมาย"],
    use_container_width=True
)

# =====================================
# 13. YEARLY SUMMARY
# =====================================

st.divider()
st.header("📊 สรุปผล KPI ทั้งปี")

yearly_pass = (
    result["สถานะ"] == "ผ่าน"
).sum()

yearly_fail = (
    result["สถานะ"] == "ไม่ผ่าน"
).sum()

yearly_pending = (
    result["สถานะ"] == "รอข้อมูล"
).sum()

y1, y2, y3 = st.columns(3)

y1.metric("ผ่านทั้งปี", int(yearly_pass))
y2.metric("ไม่ผ่านทั้งปี", int(yearly_fail))
y3.metric("รอข้อมูลทั้งปี", int(yearly_pending))

# =====================================
# 14. DOWNLOAD REPORT
# =====================================

st.divider()
st.header("📥 ดาวน์โหลดรายงาน")

export_data = result[
    [
        "เดือน",
        "KPI",
        "ผลการดำเนินงาน",
        "target",
        "unit",
        "direction",
        "สถานะ"
    ]
].rename(
    columns={
        "target": "เป้าหมาย",
        "unit": "หน่วย",
        "direction": "เกณฑ์"
    }
)

csv = export_data.to_csv(
    index=False,
    encoding="utf-8-sig"
)

st.download_button(
    label="⬇️ ดาวน์โหลดรายงาน KPI FY2570",
    data=csv,
    file_name="NICU_KPI_FY2570.csv",
    mime="text/csv"
)

st.caption(
    "NICU | โรงพยาบาลท่าศาลา | ปีงบประมาณ 2570"
)
