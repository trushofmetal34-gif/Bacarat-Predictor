import streamlit as st

# ตั้งค่าหน้าเว็บ
st.set_page_config(page_title="Baccarat Predictor v2.0", page_icon="🎯", layout="centered")

st.title("🎯 โปรแกรมนี่จัดว่ารวย!! ")
st.write("คลิกปุ่มด้านล่างเพื่อบันทึกผลไพ่และวิเคราะห์ตาถัดไปเลย")

# สร้างที่เก็บข้อมูลชั่วคราวในเว็บ
if 'history' not in st.session_state:
    st.session_state.history = []

# ปรับแถวปุ่มกดเพิ่มเป็น 4 คอลัมน์ (เพิ่มปุ่มเสมอ)
col1, col2, col3, col4 = st.columns(4)

with col1:
    if st.button("🔴 BANKER ", use_container_width=True):
        st.session_state.history.append("B")
with col2:
    if st.button("🔵 PLAYER ", use_container_width=True):
        st.session_state.history.append("P")
with col3:
    if st.button("🟢 TIE ", use_container_width=True):
        st.session_state.history.append("T")
with col4:
    if st.button("🔄 เริ่มใหม่", use_container_width=True):
        st.session_state.history = []

# ตัดประวัติให้เหลือสูงสุด 4 ตา
if len(st.session_state.history) > 4:
    st.session_state.history.pop(0)

# แสดงผลประวัติล่าสุด
if st.session_state.history:
    # แสดงสีสันตามผลที่กด
    formatted_history = []
    for x in st.session_state.history:
        if x == 'B': formatted_history.append("🔴B")
        elif x == 'P': formatted_history.append("🔵P")
        else: formatted_history.append("🟢T")
    st.subheader(f"ประวัติล่าสุด: {' ➡️ '.join(formatted_history)}")
else:
    st.subheader("ประวัติล่าสุด: ยังไม่มีข้อมูล")

# ตรรกะการวิเคราะห์สูตร (ข้ามผลเสมอในการคิดสูตรปิงปอง/มังกรทั่วไป)
# สร้างลิสต์ใหม่ที่ตัด T (เสมอ) ออก เพื่อเอาไปคำนวณเค้าไพ่หลักหลัก B และ P
clean_history = [x for x in st.session_state.history if x != 'T']
last_3 = clean_history[-3:] if len(clean_history) >= 3 else []

st.markdown("---")
st.subheader("💡 คำแนะนำตาต่อไป:")

# ตรวจสอบเงื่อนไขตาล่าสุดออกเสมอหรือไม่
if st.session_state.history and st.session_state.history[-1] == 'T':
    st.warning("🟢 ตาล่าสุดออก เสมอ (TIE)! แนะนำให้หยุดดูเชิง 1 ตา หรือแทงฝั่งเดิมก่อนหน้า")
elif last_3 == ['B', 'P', 'B']:
    st.success("🎯 เข้าสูตรปิงปอง! แนะนำแทง: **PLAYER (P)**")
elif last_3 == ['P', 'B', 'P']:
    st.error("🎯 เข้าสูตรปิงปอง! แนะนำแทง: **BANKER (B)**")
elif last_3 == ['B', 'B', 'B']:
    st.error("🔥 มังกรมา! แนะนำตาม: **BANKER (B)**")
elif last_3 == ['P', 'P', 'P']:
    st.success("🔥 มังกรมา! แนะนำตาม: **PLAYER (P)**")
else:
    st.info("⏳ กำลังเก็บข้อมูล... รออ่านเค้าไพ่ต่อไป")