import streamlit as st
import time


st.title("🧠 เกมท้าประลองคำศัพท์")

# กำหนดค่าเริ่มต้น
if "ans1_val" not in st.session_state:
    st.session_state.ans1_val = ""

if "ans2_val" not in st.session_state:
    st.session_state.ans2_val = ""

# ฟังก์ชันเริ่มเกมใหม่
def reset_game():
    st.session_state.ans1_val = ""
    st.session_state.ans2_val = ""
    st.session_state.start = time.time()
    st.session_state.is_ended = False

# หน้าสรุปคะแนน
@st.dialog("🏅 ผลการแข่งขัน")
def show_result_dialog(ans1, ans2):
    st.balloons()
    score = 0

    u_ans1 = ans1.strip().lower()
    u_ans2 = ans2.strip().lower()

    # ตรวจคำตอบข้อ 1
    if u_ans1 == "banana":
        st.success("🌟 ข้อ 1 ตอบได้ถูกต้อง!")
        score += 1
    else:
        st.error(f"❌ ข้อ 1 คำตอบไม่ถูกต้อง คุณตอบว่า '{u_ans1}'")

    # ตรวจคำตอบข้อ 2
    if u_ans2 == "bird":
        st.success("🌟 ข้อ 2 ตอบได้ถูกต้อง!")
        score += 1
    else:
        st.error(f"❌ ข้อ 2 คำตอบไม่ถูกต้อง คุณตอบว่า '{u_ans2}'")

    st.info(f"📌 คะแนนที่ทำได้: {score} / 2 คะแนน")

    if score == 2:
        st.success("🎉 ยอดเยี่ยม! คุณผ่านภารกิจแล้ว")
    else:
        st.error("😢 พยายามอีกครั้งนะ!")

# ปุ่มเริ่มต้น
st.button("🚀 เริ่มภารกิจ", on_click=reset_game)

# ระบบนับเวลาถอยหลัง
if "start" in st.session_state and not st.session_state.get("is_ended", False):
    time_left = int(30 - (time.time() - st.session_state.start))

    if time_left > 0:
        st.warning(f"⏰ เวลาที่เหลืออยู่: {time_left} วินาที")
    else:
        st.session_state.is_ended = True
        st.rerun()

st.divider()

# ช่องกรอกคำตอบ
ans1 = st.text_input(
    "ข้อ 1: Monkeys like to eat `b _ n _ n a`. 🍌",
    value=st.session_state.ans1_val,
)

ans2 = st.text_input(
    "ข้อ 2: An animal that can fly is a `b _ r d`. 🐦",
    value=st.session_state.ans2_val,
)

# บันทึกคำตอบ
st.session_state.ans1_val = ans1
st.session_state.ans2_val = ans2

# ปุ่มตรวจคำตอบ
if "start" in st.session_state and not st.session_state.get("is_ended", False):
    if st.button("📨 ยืนยันคำตอบ"):
        st.session_state.is_ended = True
        st.rerun()

    time.sleep(1)
    st.rerun()

# แสดงผลคะแนน
if st.session_state.get("is_ended", False):
    show_result_dialog(
        st.session_state.ans1_val,
        st.session_state.ans2_val
    )

st.divider()

st.write("ผู้จัดทำ: นายศศกร ศรีหาเหง่า เลขที่ 38 ม.4/5")
