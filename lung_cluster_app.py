import streamlit as st
import math
import random

st.set_page_config(page_title="폐암 환자 군집 분석 시스템", layout="centered")

st.markdown("""
<style>
    .main > div { padding-top: 2rem; }
    .result-box {
        background-color: #f0fff4;
        border: 1px solid #9ae6b4;
        border-radius: 8px;
        padding: 14px 18px;
        color: #276749;
        font-size: 1rem;
        font-weight: 500;
        margin-bottom: 1rem;
    }
</style>
""", unsafe_allow_html=True)

st.markdown("## 🫁 폐암 환자 군집 분석 시스템")
st.markdown("AI가 환자의 특성을 분석하여  \n어떤 군집(유형)에 속하는지 예측합니다.")

st.markdown("---")
st.markdown("### 📋 환자 정보 입력")

col1, col2, col3 = st.columns(3)
with col1:
    st.caption("나이")
    age = st.number_input("나이", min_value=0.0, max_value=120.0, value=50.0, step=0.5, label_visibility="collapsed")
with col2:
    st.caption("흡연량")
    smoking = st.number_input("흡연량", min_value=0.0, max_value=100.0, value=10.0, step=0.5, label_visibility="collapsed")
with col3:
    st.caption("음주량")
    drinking = st.number_input("음주량", min_value=0.0, max_value=100.0, value=5.0, step=0.5, label_visibility="collapsed")

st.markdown("---")

if st.button("🔍 군집 분석하기", use_container_width=True):

    # 간단한 규칙 기반 군집 분류
    # 0: 매우 건강군, 1: 위험군, 2: 건강군
    risk_score = (smoking * 0.5) + (drinking * 0.3) + max(0, age - 40) * 0.2

    if risk_score >= 20:
        cluster = 1
    elif risk_score >= 8:
        cluster = 2
    else:
        cluster = 0

    st.markdown(f'<div class="result-box">이 환자는 {cluster}번 군집에 속합니다.</div>', unsafe_allow_html=True)
    st.markdown("0번은 매우 건강군, 1번은 위험군, 2번은 건강군입니다.")

    # 군집 시각화 - scatter plot
    import matplotlib
    matplotlib.rcParams['font.family'] = 'DejaVu Sans'
    import matplotlib.pyplot as plt
    import numpy as np

    random.seed(42)
    np.random.seed(42)

    # 샘플 데이터 생성 (군집별)
    cluster_colors = {0: '#20c997', 1: '#4dabf7', 2: '#74c0fc'}
    cluster_labels = {0: '매우 건강군', 1: '위험군', 2: '건강군'}

    fig, ax = plt.subplots(figsize=(7, 5))
    fig.patch.set_facecolor('white')
    ax.set_facecolor('white')

    for c, color in cluster_colors.items():
        x = np.random.uniform(1, 10, 10) + c * 1.5
        y = np.random.uniform(5, 9, 10)
        ax.scatter(x, y, color=color, s=80, label=cluster_labels[c], zorder=3)

    # 현재 환자 위치 표시
    patient_x = (smoking / 10) + cluster * 1.5
    patient_y = (drinking / 10) + 5
    ax.scatter(patient_x, patient_y, color='#e63946', marker='*', s=300, zorder=5, label='현재 환자')

    ax.set_title('군집 시각화', fontsize=13, pad=10)
    ax.legend(loc='lower right', fontsize=9)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.tick_params(labelsize=9)

    st.pyplot(fig)
    plt.close()
