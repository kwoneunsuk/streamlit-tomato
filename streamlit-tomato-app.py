import streamlit as st
import pandas as pd
import joblib

# -----------------------
# 모델 & 스케일러 불러오기
# -----------------------
model = joblib.load("tomato_model.pkl")

# -----------------------
# 제목
# -----------------------
st.title("🍅 방울토마토 착과율 예측기")

st.write("내부 환경 조건을 입력하면 착과율을 예측합니다.")

# -----------------------
# 슬라이더 입력
# -----------------------
temp = st.slider("내부온도 (℃)", 10.0, 35.0, 20.0)
humidity = st.slider("내부습도 (%)", 30.0, 100.0, 70.0)
soil_temp = st.slider("지온 (℃)", 10.0, 35.0, 18.0)

# -----------------------
# 예측 버튼
# -----------------------
if st.button("예측하기"):
    
    # 입력 데이터 생성 (컬럼명 중요!)
    input_data = pd.DataFrame({
        '내부온도': [temp],
        '내부습도': [humidity],
        '지온': [soil_temp]
    })

    # 예측
    prediction = model.predict(input_scaled)

    # 결과 출력
    st.subheader("📊 예측 결과")
    st.success(f"예측 착과율: {prediction[0]:.2f} %")