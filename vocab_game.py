
import time
import streamlit as st

st.title("🍉 เกมท้าทายเติมคำศัพท์ภาษาอังกฤษ")

# คำศัพท์ทั้งหมด 10 ข้อ
questions = {
    "q1": ("🍎 ผลไม้สีแดงหรือเขียว: A _ _ l e", "apple"),
    "q2": ("🍌 ผลไม้สีเหลือง: B _ n _ n a", "banana"),
    "q3": ("🍊 ผลไม้สีส้ม: O r _ n g e", "orange"),
    "q4": ("🍋 ผลไม้รสเปรี้ยว: L _ m o n", "lemon"),
    "q5": ("🍇 ผลไม้เป็นพวง: G r _ p e s", "grapes"),
    "q6": ("🍓 ผลไม้สีแดง: S t r _ w b e r r y", "strawberry"),
    "q7": ("🍉 ผลไม้เนื้อสีแดง: W a t e r m _ l o n", "watermelon"),
    "q8": ("✏️ ใช้สำหรับเขียน: P e n c _ l", "pencil"),
    "q9": ("📚 ใช้สำหรับอ่านหนังสือ: B o o k s", "books"),
    "q10": ("🎒 ใช้สำหรับใส่ของไปโรงเรียน: B a c k p a c k", "backpack")
}

# กำหนดค่าเริ่มต้น
for key in questions:
    if key not in st.session_state:
        st.session_state[key] = ""

# ฟังก์ชันเริ่มเกมใหม่
def reset_game():
    for key in questions:
        st.session_state[key] = ""
    st.session_state.start = time.time()
    st.session_state.is_ended = False

# ฟังก์ชันแสดงผลคะแนน
@st.dialog("🏆 สรุปผลการแข่งขัน")
def show_result_dialog():
    st.balloons()
    score = 0

    for i, (key, question) in enumerate(questions.items(), 1):
        user_answer = st.session_state[key].strip().lower()
        correct_answer = question[1]

        if user_answer == correct_answer:
            st.success(f"ข้อ {i}: ถูกต้อง ✅")
            score += 1
        else:
            st.error(f"ข้อ {i}: ไม่ถูกต้อง ❌ เฉลยคือ {correct_answer}")

    st.info(f"🎯 คะแนนรวมของคุณ: {score}/10 คะแนน")

    if score == 10:
        st.success("🎉 ยอดเยี่ยม! คุณเก่งมาก")
    elif score >= 5:
        st.success("👍 ทำได้ดี! พยายามต่อไป")
    else:
        st.error("💪 ลองฝึกฝนอีกครั้งนะ!")

# ปุ่มเริ่มเกม
st.button("🎮 เริ่มเกม", on_click=reset_game)

# ระบบจับเวลา
if "start" in st.session_state and not st.session_state.get("is_ended", False):
    time_left = int(200 - (time.time() - st.session_state.start))

    if time_left > 0:
        st.warning(f"⏳ เวลาที่เหลือ: {time_left} วินาที")
    else:
        st.session_state.is_ended = True
        st.rerun()

st.divider()

st.subheader("📝 เติมคำศัพท์ภาษาอังกฤษให้ถูกต้อง")

# แสดงช่องกรอกคำตอบทั้ง 10 ข้อ
for i, (key, question) in enumerate(questions.items(), 1):
    st.text_input(
        f"ข้อ {i}: {question[0]}",
        key=key,
        disabled=st.session_state.get("is_ended", False)
    )

st.divider()

# ปุ่มส่งคำตอบ
if "start" in st.session_state and not st.session_state.get("is_ended", False):
    if st.button("📥 ส่งคำตอบ"):
        st.session_state.is_ended = True
        st.rerun()

    time.sleep(1)
    st.rerun()

# แสดงผลลัพธ์
if st.session_state.get("is_ended", False):
    show_result_dialog()

st.divider()

st.write("ผู้จัดทำ: นายศศกร ศรีหาเหง่า เลขที่ 38 ม.4/5")
