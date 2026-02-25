import streamlit as st
import random

st.title("🍀 동우의 행운 로또 번호 생성기")
st.write("버튼을 누르면 전 세계 어디서든 행운의 번호를 드립니다!")

if st.button("번호 추첨하기"):
    numbers = sorted(random.sample(range(1, 46), 6))
    st.success(f"오늘의 행운 번호: {numbers}")
    st.balloons() # 축하 효과!