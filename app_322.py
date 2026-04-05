import streamlit as st


def calculate_split(total_amount, people_count, tip_percent):
    # 팁을 포함한 이론상 총 금액 계산 (소수점 버림)
    total_with_tip = int(total_amount * (1 + tip_percent / 100))

    # 1인당 금액 계산 (100단위에서 반올림)
    if people_count > 0:
        raw_per_person = total_with_tip / people_count
        per_person_rounded = round(raw_per_person, -3)
    else:
        per_person_rounded = 0

    return int(per_person_rounded), total_with_tip


# 페이지 설정
st.set_page_config(page_title="모임 회비 관리 계산기", layout="centered")

# 타이틀 및 설명 문구 (오타 수정됨)
st.markdown("""
    <div style="text-align: center;">
        <h1>모임 회비 관리 계산기</h1>
        <p>총 금액, 인원 수, 팁 비율을 입력하여 1인당 부담할 금액을 계산합니다.</p>
    </div>
""", unsafe_allow_html=True)  # 이 부분이 수정되었습니다.

# 초기화 로직을 위한 세션 상태
if 'total' not in st.session_state:
    st.session_state.total = 0
if 'people' not in st.session_state:
    st.session_state.people = 1
if 'tip' not in st.session_state:
    st.session_state.tip = 0


def reset_all():
    st.session_state.total = 0
    st.session_state.people = 1
    st.session_state.tip = 0


col1, col2 = st.columns(2)

with col1:
    in_total = st.number_input("총 금액(원)", value=st.session_state.total, step=1000, key='total')
    in_people = st.number_input("인원 수(명)", min_value=1, value=st.session_state.people, step=1, key='people')
    in_tip = st.slider("팁/서비스 비율(%)", 0, 20, value=st.session_state.tip, key='tip')

    btn_col1, btn_col2 = st.columns(2)
    with btn_col1:
        calc_trigger = st.button("계산하기", type="primary", use_container_width=True)
    with btn_col2:
        st.button("초기화", on_click=reset_all, use_container_width=True)

with col2:
    if calc_trigger:
        per_person, total_tip = calculate_split(in_total, in_people, in_tip)
        st.metric("1인당 금액(원)", f"{per_person:,}")
        st.metric("팁 포함 총 금액(원)", f"{total_tip:,}")
    else:
        st.metric("1인당 금액(원)", "0")
        st.metric("팁 포함 총 금액(원)", "0")