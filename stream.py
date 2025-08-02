import streamlit as st
import pandas as pd

# 구글 스프레드시트 CSV 다운로드 URL
CSV_URL = "https://docs.google.com/spreadsheets/d/15K2rfowOM4W4ePFM89lleFrqG4rOdG457MBUo2gzuxA/export?format=csv"

# 데이터 불러오기
@st.cache_data
def load_data():
    df = pd.read_csv(CSV_URL, encoding='utf-8')
    # 컬럼명 앞뒤 공백 제거
    df.columns = df.columns.str.strip()
    # '날짜' 컬럼 확인
    if '날짜' not in df.columns:
        st.error(f"데이터에 '날짜' 컬럼이 없습니다. 현재 컬럼: {df.columns.tolist()}")
        st.write(df.head())
        return pd.DataFrame()
    # '분류' 컬럼 확인
    if '분류' not in df.columns:
        st.error(f"데이터에 '분류' 컬럼이 없습니다. 현재 컬럼: {df.columns.tolist()}")
        st.write(df.head())
        return pd.DataFrame()
    df['날짜'] = pd.to_datetime(df['날짜'])
    return df

# Streamlit UI
st.title("ESG 기사 대시보드")


# 캐시 비우기 버튼
if st.button('🔄 데이터 새로고침(캐시 비우기)'):
    st.cache_data.clear()
    st.experimental_rerun()

# 데이터 로드
df = load_data()

# 분류 필터 (멀티 선택)
category = st.multiselect(
    "보고 싶은 ESG 분류를 선택하세요",
    options=['E', 'S', 'G'],
    default=['E', 'S', 'G']
)


# 데이터프레임 비어있을 때 전체 데이터와 컬럼 출력
if df.empty:
    st.warning('데이터프레임이 비어 있습니다. 원본 데이터를 아래에 출력합니다.')
    st.write('컬럼:', df.columns.tolist())
    st.write(df)
    st.stop()

# 필터링
filtered_df = df[df['분류'].isin(category)]

# 결과 출력
st.subheader("🔍 선택된 기사 제목")
for idx, row in filtered_df.iterrows():
    st.write(f"- {row['제목']} ({row['날짜'].date()})")
