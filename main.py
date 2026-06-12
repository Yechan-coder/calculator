import streamlit as st
import math

st.set_page_config(page_title="고급 계산기", page_icon="🧮")

st.title("🧮 고급 계산기 웹앱")

operation = st.selectbox(
    "연산을 선택하세요",
    ["사칙연산", "모듈러 연산", "지수 연산", "로그 연산"]
)

# 사칙연산
if operation == "사칙연산":
    num1 = st.number_input("첫 번째 수", value=0.0)
    num2 = st.number_input("두 번째 수", value=0.0)

    operator = st.selectbox("연산자", ["+", "-", "×", "÷"])

    if st.button("계산"):
        if operator == "+":
            result = num1 + num2
        elif operator == "-":
            result = num1 - num2
        elif operator == "×":
            result = num1 * num2
        elif operator == "÷":
            if num2 != 0:
                result = num1 / num2
            else:
                result = "0으로 나눌 수 없습니다."

        st.success(f"결과: {result}")

# 모듈러 연산
elif operation == "모듈러 연산":
    num1 = st.number_input("나누어지는 수", value=0, step=1)
    num2 = st.number_input("나누는 수", value=1, step=1)

    if st.button("계산"):
        if num2 != 0:
            result = num1 % num2
            st.success(f"나머지: {result}")
        else:
            st.error("0으로 나눌 수 없습니다.")

# 지수 연산
elif operation == "지수 연산":
    base = st.number_input("밑", value=2.0)
    exponent = st.number_input("지수", value=2.0)

    if st.button("계산"):
        result = base ** exponent
        st.success(f"결과: {result}")

# 로그 연산
elif operation == "로그 연산":
    number = st.number_input("진수", min_value=0.0001, value=10.0)
    base = st.number_input("밑", min_value=0.0001, value=10.0)

    if st.button("계산"):
        try:
            result = math.log(number, base)
            st.success(f"log₍{base}₎({number}) = {result}")
        except ValueError:
            st.error("올바른 값을 입력하세요.")
