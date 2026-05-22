import streamlit as st

st.title("🎈 간단한 계산기")

st.write("두 숫자를 입력하고, 원하는 연산을 선택하세요.")

num1 = st.number_input("첫 번째 숫자", value=0.0, format="%f")
num2 = st.number_input("두 번째 숫자", value=0.0, format="%f")
operation = st.selectbox("연산 선택", ["덧셈", "뺄셈", "곱셈", "나눗셈"])

result = None
error_message = None

if operation == "덧셈":
    result = num1 + num2
elif operation == "뺄셈":
    result = num1 - num2
elif operation == "곱셈":
    result = num1 * num2
elif operation == "나눗셈":
    if num2 == 0:
        error_message = "0으로 나눌 수 없습니다. 다른 숫자를 입력하세요."
    else:
        result = num1 / num2

if error_message:
    st.error(error_message)
elif result is not None:
    st.success(f"결과: {result}")
