import streamlit as st

st.set_page_config(page_title="자기소개 페이지", page_icon="👤", layout="centered")

st.title("👋 안녕하세요!")
st.subheader("나의 자기소개 페이지에 오신 것을 환영합니다.")

st.markdown("---")

st.header("📌 기본 정보")
st.write("반재훈 / 2007년생 / 대한민국")

st.header("📝 소개 글")
st.write(
    "나의 주요 경험, 목표, 가치관 등을 여기에 적어보세요.\n\n"
    "이 부분은 자유롭게 수정해서 나만의 이야기를 만들어갈 수 있습니다."
)

st.header("🎯 관심 분야")
st.write(
    "- 예: 데이터 분석, 웹 개발, 디자인\n"
    "- 예: 머신러닝, 프론트엔드, 프로젝트 관리\n"
    "- 예: 커뮤니케이션, 협업, 문제 해결"
)

st.header("🎓 학력 & 전공")
st.write(
    "- 학교: 청주교육대학교\n"
    "- 전공: 음악교육학과 / 성악\n"
    "- 학위: X\n"
    "- 26학번 재학중"
)

st.header("🏠 거주지")
st.write(
    "- 현재 거주지: 예) 세종\n"
    "- 선호하는 거주 형태: 예) 도시\n"
    "- 산책하기"
)

st.header("🧠 성격 유형 (MBTI)")
st.write(
    "- MBTI: 예) ISFP\n"
    "- 나의 특징: 에너지, 의사결정, 생활 양식 등\n"
    "- 팀과의 협업에서 나타나는 장점"
)

st.header("📚 스킬 & 도구")
st.write(
    "- 스킬 1\n"
    "- 스킬 2\n"
    "- 사용 도구 또는 언어"
)

st.header("📫 연락처")
st.write(
    "이메일: your.email@example.com\n"
    "링크드인: https://www.linkedin.com/in/yourprofile\n"
    "GitHub: https://github.com/yourusername"
)

st.markdown("---")
st.write("이 페이지는 나중에 언제든지 내용을 수정하여 자신만의 자기소개 페이지로 완성할 수 있습니다.")
