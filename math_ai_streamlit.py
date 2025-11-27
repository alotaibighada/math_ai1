import streamlit as st

# إعداد الصفحة
st.set_page_config(page_title="Math AI – البرنامج الحسابي", layout="centered")

# إضافة خلفية صورة أرقام عبر CSS مع تحسين وضوح النصوص والأزرار
st.markdown(
    """
    <style>
    .stApp {
        background-image: url("https://images.unsplash.com/photo-1518770660439-4636190af475?auto=format&fit=crop&w=1050&q=80");
        background-size: cover;
        background-attachment: fixed;
        color: white;
        font-family: Arial, sans-serif;
    }
    /* مربعات إدخال الأرقام */
    .stTextInput>div>div>input {
        background: rgba(255,255,255,0.9);
        color: black;
        font-size: 1.2em;
        padding: 0.5em;
        border-radius: 5px;
        border: 1px solid #ccc;
        text-align: center;
    }
    /* زر الحساب */
    .stButton>button {
        background-color: #4CAF50;
        color: white;
        height: 3em;
        width: 100%;
        border-radius: 8px;
        border: none;
        font-weight: bold;
        font-size: 1.1em;
    }
    /* أزرار العمليات الحسابية */
    .stRadio>div>div {
        background: rgba(255,255,255,0.8);
        padding: 0.3em;
        border-radius: 5px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# عنوان البرنامج مرتب بالعربية والإنجليزية
st.title("Math AI – البرنامج الحسابي 🧮")

# تعليمات قصيرة
st.markdown("مرحبًا! أدخل الرقمين في المربعات، اختر العملية الحسابية، ثم اضغط على **احسب** للحصول على النتيجة.")

# إدخال الأرقام عبر مربعات نصية (number_input)
col1, col2 = st.columns(2)
num1 = col1.number_input("الرقم الأول:", value=0)
num2 = col2.number_input("الرقم الثاني:", value=0)

# اختيار العملية الحسابية
operation = st.radio(
    "اختر العملية الحسابية:",
    ["جمع", "طرح", "ضرب", "قسمة"],
    horizontal=True
)

# سجل النتائج في الجلسة
if 'history' not in st.session_state:
    st.session_state.history = []

# زر الحساب
if st.button("احسب"):
    result = None
    if operation == "جمع":
        result = num1 + num2
        symbol = "+"
    elif operation == "طرح":
        result = num1 - num2
        symbol = "-"
    elif operation == "ضرب":
        result = num1 * num2
        symbol = "×"
    elif operation == "قسمة":
        if num2 != 0:
            result = num1 / num2
            symbol = "÷"
        else:
            st.error("❌ لا يمكن القسمة على صفر")

    if result is not None:
        st.success(f"✅ {num1} {symbol} {num2} = {result}")
        st.session_state.history.append(f"{num1} {symbol} {num2} = {result}")

# عرض سجل النتائج بشكل جذاب
if st.session_state.history:
    st.subheader("📜 سجل العمليات السابقة")
    for idx, item in enumerate(reversed(st.session_state.history), 1):
        st.write(f"{idx}. {item}")

# أزرار إضافية للتفاعل
col_reset, col_clear = st.columns(2)
if col_reset.button("🔄 إعادة تعيين الأرقام"):
    st.experimental_rerun()
if col_clear.button("🗑️ مسح سجل النتائج"):
    st.session_state.history = []
    st.experimental_rerun()

# نص توضيحي إضافي
st.info("يمكنك كتابة الأرقام مباشرة في المربعات، اختيار العملية، ومتابعة سجل العمليات في نفس الصفحة.")
