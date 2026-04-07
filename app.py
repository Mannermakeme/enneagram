import random
import streamlit as st

st.set_page_config(page_title="에니어그램 테스트", page_icon="🧭", layout="wide")

TYPE_DESCRIPTIONS = {
    "1번": "원칙, 기준, 올바름을 중시하는 경향",
    "2번": "도움, 돌봄, 관계적 따뜻함을 중시하는 경향",
    "3번": "성취, 효율, 결과를 중시하는 경향",
    "4번": "감정, 개성, 진정성을 중시하는 경향",
    "5번": "분석, 거리두기, 지적 이해를 중시하는 경향",
    "6번": "안전, 대비, 신뢰를 중시하는 경향",
    "7번": "가능성, 즐거움, 확장을 중시하는 경향",
    "8번": "주도권, 힘, 직설성을 중시하는 경향",
    "9번": "평온, 조화, 갈등 최소화를 중시하는 경향",
}

# 응답 문구만 보이고 숫자는 안 보이게
CHOICES = {
    "전혀 아니다": 1,
    "아니다": 2,
    "보통이다": 3,
    "그렇다": 4,
    "매우 그렇다": 5,
}

# 간단 검사 예시
SIMPLE_QUESTIONS = {
    "1번": [
        "나는 원칙과 기준을 중요하게 여긴다.",
        "나는 실수 없이 제대로 처리하려는 편이다.",
    ],
    "2번": [
        "나는 다른 사람을 돕고 보살피는 데 의미를 느낀다.",
        "나는 주변 사람의 필요를 잘 알아차리는 편이다.",
    ],
    "3번": [
        "나는 성취와 결과를 중요하게 생각한다.",
        "나는 목표를 세우면 효율적으로 움직이려는 편이다.",
    ],
    "4번": [
        "나는 감정의 깊이와 진정성을 중요하게 여긴다.",
        "나는 평범함보다 나만의 개성을 드러내고 싶다.",
    ],
    "5번": [
        "나는 사람들과 거리를 두고 생각을 정리할 시간이 필요하다.",
        "나는 감정보다 이해와 분석이 먼저인 편이다.",
    ],
    "6번": [
        "나는 위험이나 문제를 미리 예상하는 편이다.",
        "나는 쉽게 신뢰하기보다 확인하고 점검하는 편이다.",
    ],
    "7번": [
        "나는 새로운 가능성과 재미를 추구하는 편이다.",
        "나는 답답한 상황에 오래 묶이는 것을 싫어한다.",
    ],
    "8번": [
        "나는 강하게 밀어붙여야 할 때 주저하지 않는 편이다.",
        "나는 직설적으로 말하는 편이다.",
    ],
    "9번": [
        "나는 갈등 없이 평온한 분위기를 선호한다.",
        "나는 웬만하면 주변과 조화를 이루고 싶다.",
    ],
}

# 정밀 검사 예시
DETAILED_QUESTIONS = {
    "1번": [
        "나는 옳고 그름의 기준이 분명한 편이다.",
        "나는 스스로를 자주 점검하고 바로잡으려 한다.",
        "나는 일을 맡으면 대충 넘기기 어렵다.",
    ],
    "2번": [
        "나는 다른 사람이 필요로 하는 것을 민감하게 느끼는 편이다.",
        "나는 내가 아끼는 사람을 위해 시간을 많이 쓰는 편이다.",
        "나는 따뜻하고 도움이 되는 사람으로 보이고 싶다.",
    ],
    "3번": [
        "나는 성과를 내는 것이 중요하다고 느낀다.",
        "나는 비효율적인 방식이 답답하게 느껴진다.",
        "나는 인정받을 만한 결과를 만들고 싶다.",
    ],
    "4번": [
        "나는 내 감정을 깊이 느끼는 편이다.",
        "나는 남들과 똑같은 느낌보다 특별함을 원한다.",
        "나는 진짜 내 마음을 표현하는 것이 중요하다.",
    ],
    "5번": [
        "나는 혼자 생각하고 정리하는 시간이 꼭 필요하다.",
        "나는 쉽게 에너지가 소모되어 거리를 두고 싶을 때가 있다.",
        "나는 충분히 이해한 뒤에 움직이고 싶다.",
    ],
    "6번": [
        "나는 확신이 없으면 계속 확인하게 된다.",
        "나는 신뢰할 수 있는 기준이나 사람이 중요하다.",
        "나는 문제가 생길 가능성을 먼저 떠올리는 편이다.",
    ],
    "7번": [
        "나는 답답한 현실보다 새로운 선택지를 찾고 싶다.",
        "나는 재미있고 흥미로운 것을 빨리 발견하는 편이다.",
        "나는 힘든 감정에 오래 머무르기보다 벗어나고 싶다.",
    ],
    "8번": [
        "나는 약하게 보이기보다 강하게 보이고 싶다.",
        "나는 통제권을 남에게 쉽게 넘기지 않는다.",
        "나는 부당하다고 느끼면 바로 대응하는 편이다.",
    ],
    "9번": [
        "나는 갈등 상황이 생기면 피하고 싶을 때가 많다.",
        "나는 편안하고 안정된 흐름을 좋아한다.",
        "나는 내 의견보다 전체 분위기를 먼저 보는 편이다.",
    ],
}


def flatten_questions(question_bank, mode_name):
    questions = []
    for enneatype, texts in question_bank.items():
        for idx, text in enumerate(texts, start=1):
            questions.append(
                {
                    "id": f"{mode_name}_{enneatype}_{idx}",
                    "type": enneatype,
                    "text": text,
                }
            )
    return questions


def get_shuffled_questions(mode_name, question_bank):
    order_key = f"{mode_name}_question_order"

    if order_key not in st.session_state:
        questions = flatten_questions(question_bank, mode_name)
        random.shuffle(questions)
        st.session_state[order_key] = questions

    return st.session_state[order_key]


def reset_question_order(mode_name, question_bank):
    questions = flatten_questions(question_bank, mode_name)
    random.shuffle(questions)
    st.session_state[f"{mode_name}_question_order"] = questions

    # 기존 응답도 같이 초기화
    for q in questions:
        response_key = f"answer_{q['id']}"
        if response_key in st.session_state:
            del st.session_state[response_key]


def render_test(mode_name, question_bank):
    questions = get_shuffled_questions(mode_name, question_bank)

    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("질문 순서 다시 섞기", key=f"shuffle_{mode_name}"):
            reset_question_order(mode_name, question_bank)
            st.rerun()

    with col2:
        if st.button("응답 초기화", key=f"reset_{mode_name}"):
            for q in questions:
                response_key = f"answer_{q['id']}"
                if response_key in st.session_state:
                    del st.session_state[response_key]
            st.rerun()

    st.divider()

    for i, q in enumerate(questions, start=1):
        st.write(f"**문항 {i}**")
        st.radio(
            q["text"],
            options=list(CHOICES.keys()),
            index=2,
            key=f"answer_{q['id']}",
            horizontal=True,
        )
        st.write("")

    if st.button("결과 보기", key=f"result_{mode_name}"):
        scores_by_type = {f"{n}번": [] for n in range(1, 10)}

        for q in questions:
            selected_text = st.session_state.get(f"answer_{q['id']}", "보통이다")
            score = CHOICES[selected_text]
            scores_by_type[q["type"]].append(score)

        averages = {}
        for enneatype, values in scores_by_type.items():
            if values:
                averages[enneatype] = sum(values) / len(values)
            else:
                averages[enneatype] = 0

        ranked = sorted(averages.items(), key=lambda x: x[1], reverse=True)
        top3 = ranked[:3]

        st.divider()
        st.subheader("검사 결과")

        for i, (enneatype, score) in enumerate(top3, start=1):
            st.write(f"**{i}. {enneatype}**  |  평균 점수: **{score:.2f}**")
            st.caption(TYPE_DESCRIPTIONS[enneatype])

        with st.expander("전체 유형 점수 보기"):
            for enneatype, score in ranked:
                st.write(f"{enneatype}: {score:.2f}")

        st.info("이 결과는 자기이해를 돕기 위한 참고용입니다. 최종 유형은 점수뿐 아니라 핵심 동기와 반복 패턴을 함께 보는 것이 좋습니다.")


st.title("에니어그램 테스트")
st.write("간단 검사와 정밀 검사를 나누어 볼 수 있는 초안입니다.")

mode = st.radio(
    "검사 유형 선택",
    ["간단 검사", "정밀 검사"],
    horizontal=True,
)

st.divider()

if mode == "간단 검사":
    st.header("간단 검사")
    st.caption("빠르게 성향 후보를 확인하는 버전")
    render_test("simple", SIMPLE_QUESTIONS)

else:
    st.header("정밀 검사")
    st.caption("조금 더 자세하게 확인하는 버전")
    render_test("detailed", DETAILED_QUESTIONS)