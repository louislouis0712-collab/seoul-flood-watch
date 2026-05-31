import streamlit as st

# 자치구별 데이터
seoul_district_data = {
    "강남구": {"impervious": 80.5, "elevation": 35.0, "sewer_capacity": 60},
    "강동구": {"impervious": 65.2, "elevation": 42.0, "sewer_capacity": 70},
    "강북구": {"impervious": 52.1, "elevation": 95.0, "sewer_capacity": 80},
    "강서구": {"impervious": 62.4, "elevation": 25.0, "sewer_capacity": 65},
    "관악구": {"impervious": 58.7, "elevation": 85.0, "sewer_capacity": 70},
    "광진구": {"impervious": 72.3, "elevation": 38.0, "sewer_capacity": 65},
    "구로구": {"impervious": 75.8, "elevation": 40.0, "sewer_capacity": 55},
    "금천구": {"impervious": 74.2, "elevation": 45.0, "sewer_capacity": 55},
    "노원구": {"impervious": 55.4, "elevation": 75.0, "sewer_capacity": 75},
    "도봉구": {"impervious": 53.9, "elevation": 80.0, "sewer_capacity": 75},
    "동대문구": {"impervious": 82.1, "elevation": 32.0, "sewer_capacity": 60},
    "동작구": {"impervious": 76.5, "elevation": 50.0, "sewer_capacity": 58},
    "마포구": {"impervious": 70.8, "elevation": 36.0, "sewer_capacity": 70},
    "서대문구": {"impervious": 61.2, "elevation": 65.0, "sewer_capacity": 70},
    "서초구": {"impervious": 72.5, "elevation": 45.0, "sewer_capacity": 65},
    "성동구": {"impervious": 74.1, "elevation": 28.0, "sewer_capacity": 60},
    "성북구": {"impervious": 60.3, "elevation": 70.0, "sewer_capacity": 75},
    "송파구": {"impervious": 71.9, "elevation": 33.0, "sewer_capacity": 75},
    "양천구": {"impervious": 73.6, "elevation": 27.0, "sewer_capacity": 85},
    "영등포구": {"impervious": 78.2, "elevation": 22.0, "sewer_capacity": 60},
    "용산구": {"impervious": 66.4, "elevation": 41.0, "sewer_capacity": 68},
    "은평구": {"impervious": 57.2, "elevation": 82.0, "sewer_capacity": 72},
    "종로구": {"impervious": 54.1, "elevation": 90.0, "sewer_capacity": 75},
    "중구": {"impervious": 79.3, "elevation": 48.0, "sewer_capacity": 70},
    "중랑구": {"impervious": 71.2, "elevation": 35.0, "sewer_capacity": 62}
}

st.title("🌊 FloodWatch Seoul")
st.subheader("도시 홍수 위험도 예측 대시보드")

available_dates = ["2026-07-01 (보통 비)", "2026-07-02 (집중 호우)", "2026-07-03 (약한 비)", "2026-07-04 (많은 비)"]
selected_date_raw = st.sidebar.selectbox("예측 날짜 선택", available_dates)
selected_date = selected_date_raw.split(" ")[0]

weather_forecast = {"2026-07-01": 25.0, "2026-07-02": 110.0, "2026-07-03": 5.0, "2026-07-04": 85.0}
rain_amount = weather_forecast[selected_date]

district_list = list(seoul_district_data.keys())
selected_district = st.sidebar.selectbox("대상 자치구 선택", district_list)

info = seoul_district_data[selected_district]
rain_score = min((rain_amount / 150.0) * 100, 100) 
elevation_score = max(100 - info["elevation"], 0)
sewer_score = 100 - info["sewer_capacity"]

risk_score = round((rain_score * 0.40) + (info["impervious"] * 0.25) + (elevation_score * 0.20) + (sewer_score * 0.15), 1)

st.subheader(f"📊 [{selected_date}] {selected_district} 분석 결과")
col1, col2, col3 = st.columns(3)
col1.metric("예상 강수량", f"{rain_amount} mm")
col2.metric("불투수면적률", f"{info['impervious']} %")
col3.metric("평균 고도", f"{info['elevation']} m")

if risk_score >= 68:
    st.error(f"🚨 최종 위험도 점수: {risk_score}점 [매우 위험]")
elif risk_score >= 55:
    st.warning(f"⚠️ 최종 위험도 점수: {risk_score}점 [위험]")
else:
    st.success(f"✅ 최종 위험도 점수: {risk_score}점 [안전/주의]")
