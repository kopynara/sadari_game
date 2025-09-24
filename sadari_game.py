import streamlit as st
import random

st.title("🎲 회의 테이블 사다리 게임 🤹‍♀️")

# 팀 입력 (기본값 3팀)
teams = st.text_input("팀 이름 입력 (쉼표로 구분)", "1팀, 2팀, 3팀")

# 타임 슬롯 고정
time_slots = [
    "14:30~15:30 (1타임)",
    "15:30~16:30 (2타임)",
    "16:30~18:00 (3타임 ✨ 보너스 30분 포함)"
]

if st.button("사다리 돌리기 🚀"):
    team_list = [t.strip() for t in teams.split(",") if t.strip()]

    if len(team_list) != 3:
        st.error("⚠️ 팀은 반드시 3팀이어야 합니다!")
    else:
        # 팀 순서를 랜덤으로 섞고, 타임 슬롯과 매칭
        random.shuffle(team_list)
        result = dict(zip(time_slots, team_list))

        st.subheader("🎉 오늘의 최종 배정 결과 🏆")
        st.balloons()

        # ✅ 녹색 버튼 스타일 블럭 3개만 출력
        for slot, team in result.items():
            st.markdown(
                f"""
                <div style="background-color:#4CAF50;
                            padding:25px;
                            border-radius:12px;
                            text-align:center;
                            font-size:26px;
                            color:white;
                            font-weight:bold;
                            margin:12px 0;">
                    {slot} ← {team}
                </div>
                """,
                unsafe_allow_html=True
            )
