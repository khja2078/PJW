import streamlit as st

# 1. 세션 상태 초기화
if 'hearts' not in st.session_state:
    st.session_state.hearts = 3
if 'current_idx' not in st.session_state:
    st.session_state.current_idx = 0
if 'streak' not in st.session_state:
    st.session_state.streak = 0
if 'show_wrong_page' not in st.session_state:
    st.session_state.show_wrong_page = False  # 오답 확인 화면 제어 변수

# 문제 은행 데이터
quiz_data = [
    {"q": "Artificial Intelligence", "a": "인공지능"},
    {"q": "apple", "a": "사과"},
    {"q": "optimization", "a": "최적화"},
    {"q": "school", "a": "학교"},
    {"q": "phenomenon", "a": "현상"},
    {"q": "theory", "a": "이론"},
    {"q": "dicovery", "a": "발견"},
    {"q": "outcome", "a": "결과"},
    {"q": "terminology", "a": "용어"},
    {"q": "somehow", "a": "어떻게든"},
    {"q": "commonplace", "a": "일상적인"},
    {"q": "electric", "a": "전기의"},
    {"q": "halt", "a": "중지"},
    {"q": "gratitude", "a": "감사"},
    {"q": "extension", "a": "연장"}
]

st.title("🧠 AI 학습 퀴즈 앱")

# 퀴즈 진행 중이고, 하트가 남아있을 때
if st.session_state.hearts > 0 and st.session_state.current_idx < len(quiz_data):
    
    # ❌ [오답 확인 화면] 틀렸을 때 거대 하트와 정답을 보여주는 화면
    if st.session_state.show_wrong_page:
        prev_item = quiz_data[st.session_state.current_idx]
        
        # 🔥 화면 중앙에 아주 커다란 깨진 하트 표시!
        st.markdown("<h1 style='text-align: center; font-size: 100px;'>💔</h1>", unsafe_allow_html=True)
        
        st.error(f"틀렸습니다! 하트가 1개 깎입니다. (남은 하트: {st.session_state.hearts}개)")
        st.info(f"💡 정답은 **[{prev_item['a']}]** 입니다.")
        
        # 사용자가 정답을 확인하고 누르는 버튼
        if st.button("다음 문제로 넘어가기 ➡️"):
            st.session_state.current_idx += 1  # 다음 문제 번호로 증가
            st.session_state.show_wrong_page = False  # 오답 화면 해제
            st.rerun()
            
    # 📝 [일반 퀴즈 풀이 화면]
    else:
        # 상단 상태 표시
        st.subheader(f"남은 하트: {'❤️' * st.session_state.hearts}")
        st.caption(f"🔥 현재 {st.session_state.streak}문제 연속 정답 중!")
        
        # 문제 출제
        item = quiz_data[st.session_state.current_idx]
        st.write(f"**문제 {st.session_state.current_idx + 1}:** {item['q']}")
        
        user_input = st.text_input("정답을 입력하세요", key=f"input_{st.session_state.current_idx}")
        
        if st.button("제출"):
            if user_input == item['a']:
                st.session_state.streak += 1  # 정답 시 연속 카운트 +1
                
                # [보상 룰] 2문제 연속으로 맞추면 하트 1개 충전!
                if st.session_state.streak == 2:
                    if st.session_state.hearts < 3:
                        st.session_state.hearts += 1
                        st.success("🎉 2문제 연속 정답! 보너스 하트 1개 획득! ❤️")
                    else:
                        st.success("🎉 정답입니다! (이미 하트가 가득 차 있습니다)")
                    st.session_state.streak = 0
                else:
                    st.success("정답입니다! 🎉")
                
                st.session_state.current_idx += 1  # 정답일 땐 바로 다음 문제로
                st.rerun()
                
            else:
                # 틀렸을 때 로직
                st.session_state.streak = 0  # 연속 정답 리셋
                st.session_state.hearts -= 1  # 하트 차감
                st.session_state.show_wrong_page = True  # 오답 확인 화면 켜기
                st.rerun()

# 하트를 다 썼을 때 (게임오버)
elif st.session_state.hearts <= 0:
    st.markdown("<h1 style='text-align: center; font-size: 120px;'>☠️</h1>", unsafe_allow_html=True)
    st.error("💔 게임 오버! 하트를 모두 다 썼어요.")
    if st.button("다시 처음부터 도전하기"):
        st.session_state.hearts = 3
        st.session_state.current_idx = 0
        st.session_state.streak = 0
        st.session_state.show_wrong_page = False
        st.rerun()

# 모든 문제를 다 맞췄을 때 (성공)
else:
    st.balloons()
    st.success("모든 문제를 맞혔습니다! 대단해요! 🏆")
    if st.button("처음부터 다시 하기"):
        st.session_state.hearts = 3
        st.session_state.current_idx = 0
        st.session_state.streak = 0
        st.session_state.show_wrong_page = False
        st.rerun()
