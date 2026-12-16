import requests
import streamlit as st

FORM_URL = "https://formspree.io/f/xgayzkjo" 

st.title("📋 استبيان التعارف")
st.write("فضلاً عبّ الأسئلة الـ 10 التالية واضغط إرسال:")

q1 = st.text_input("1. ما هو اسمك؟")
q2 = st.text_input("2. من وين أنت؟")
q3 = st.number_input("3. كم عمرك؟", min_value=5, max_value=100, step=1)
q4 = st.text_input("4. ما هي رياضتك المفضلة؟")
q5 = st.text_input("5. ما هي هوايتك؟")
q6 = st.text_input("6. ما هي أكلتك المفضلة؟")
q7 = st.text_input("7. ما هو لونك المفضل؟")
q8 = st.text_input("8. ما هو أفضل فيلم أو مسلسل تابعته؟")
q9 = st.text_input("9. ما هي الدولة التي تتمنى زيارتها؟")
q10 = st.text_area("10. كلمة أو نصيحة تود إضافتها؟")

if st.button("إرسال الإجابات 📩"):
    if q1 == "":
        st.warning("فضلاً اكتب اسمك على الأقل قبل الإرسال!")
    else:
        data = {
            "الاسم": q1,
            "المدينة": q2,
            "العمر": q3,
            "الرياضة المفضلة": q4,
            "الهواية": q5,
            "الأكلة المفضلة": q6,
            "اللون المفضل": q7,
            "أفضل فيلم أو مسلسل": q8,
            "دولة تتمنى زيارتها": q9,
            "رسالة إضافية": q10,
        }

        response = requests.post(
            FORM_URL, json=data, headers={"Accept": "application/json"}
        )

        if response.status_code == 200:
            st.success(f"شكراً لك يا {q1}! تم إرسال إجاباتك بنجاح 🎉")
        else:
            st.error("حدث خطأ أثناء الإرسال، تأكد من الاتصال بالإنترنت.")