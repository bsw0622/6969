import streamlit as st
from datetime import time

# 1. 웹 페이지의 기본 제목과 레이아웃 설정
st.set_page_config(page_title="카페인 & 수면 계산기", page_icon="☕")

# 2. 화면 전환을 기억하기 위한 '상태 변수(session_state)' 초기화
# 웹은 버튼을 누를 때마다 코드가 처음부터 다시 실행되므로, 현재 몇 번 화면인지 기억해야 합니다.
if "page" not in st.session_state:
    st.session_state.page = 1  # 시작은 1번 화면
if "user_data" not in st.session_state:
    st.session_state.user_data = {}  # 사용자가 입력한 정보를 저장할 공간

# 3. 음료별 기본 카페인 함량 (mg) - 실제 제품마다 다르므로 '예시 값'으로 표시
DRINK_CAFFEINE = {
    "아메리카노 (1잔)": 150,       # 예시 값
    "에너지 음료 (1캔)": 100,     # 예시 값
    "콜라 (1캔)": 35,             # 예시 값
    "녹차 (1잔)": 25,             # 예시 값
    "핫식스/레드불 등 고카페인": 120 # 예시 값
}

# --- [1번 화면: 정보 입력] ---
if st.session_state.page == 1:
    st.title("☕ 카페인 섭취 & 수면 계산기")
    st.write("오늘 마신 음료와 몸무게, 섭취 시간을 입력해 주세요.")

    # 몸무게 입력 (최소 20kg ~ 최대 200kg)
    weight = st.number_input("몸무게 (kg)", min_value=20.0, max_value=200.0, value=60.0, step=0.5)

    # 음료 종류 선택
    drink_name = st.selectbox("마신 음료 종류", list(DRINK_CAFFEINE.keys()))

    # 음료 1개당 카페인 함량 (자동으로 예시 값이 들어가며, 직접 수정 가능)
    caffeine_per_unit = st.number_input(
        "음료 1개당 카페인 함량 (mg) [기본값은 예시 값입니다]",
        min_value=0,
        max_value=500,
        value=DRINK_CAFFEINE[drink_name],
        step=5
    )

    # 수량 입력
    quantity = st.number_input("마신 수량 (잔/캔)", min_value=1, max_value=20, value=1, step=1)

    # 섭취 시간 입력
    intake_time = st.time_input("음료를 마신 시간", value=time(15, 0))

    # 확인 버튼
    if st.button("확인", type="primary"):
        # 입력한 값들을 기억 공간(user_data)에 저장
        st.session_state.user_data = {
            "weight": weight,
            "drink_name": drink_name,
            "caffeine_per_unit": caffeine_per_unit,
            "quantity": quantity,
            "total_caffeine": caffeine_per_unit * quantity,
            "intake_time": intake_time
        }
        # 2번 화면으로 이동 후 화면 새로고침
        st.session_state.page = 2
        st.rerun()

# --- [2번 화면: 기능 선택] ---
elif st.session_state.page == 2:
    st.title("무엇을 계산할까요?")
    
    data = st.session_state.user_data
    st.info(f"입력 정보: {data['weight']}kg / {data['drink_name']} {data['quantity']}개 (총 {data['total_caffeine']}mg) / 섭취 시각 {data['intake_time'].strftime('%H:%M')}")

    # 두 개의 버튼을 나란히 배치
    col1, col2 = st.columns(2)
    with col1:
        if st.button("📊 카페인 섭취량 계산", use_container_width=True):
            st.session_state.page = 3
            st.rerun()
    with col2:
        if st.button("😴 취침시간 계산", use_container_width=True):
            st.session_state.page = 4
            st.rerun()

    st.write("")
    if st.button("← 다시 입력하기 (1번 화면)"):
        st.session_state.page = 1
        st.rerun()

# --- [임시 안내: 다음 단계에서 채울 3, 4번 화면] ---
elif st.session_state.page in [3, 4]:
    st.title(f"{st.session_state.page}번 화면 (준비 중)")
    st.write("다음 단계에서 이 화면의 계산 로직과 그래프를 추가할 예정입니다!")
    if st.button("← 선택 화면으로 돌아가기 (2번 화면)"):
        st.session_state.page = 2
        st.rerun()