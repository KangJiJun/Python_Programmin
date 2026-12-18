import solved_ac_api
import db
import random as rand
import streamlit as st
import pandas as pd
from math import ceil

problem_searcher = solved_ac_api.ProblemSearcher()
data_manager = db.DB(db.DB_PATH)

st.title("레이디버그🐞와 함께 하는 정🥵말😆로 재@미🤣있는 랜❓덤 디팬🧿스")
st.image("./image_src/ladybug.png",caption="lovely_ladybug_is_my_only_love")

st.divider()

DEFAULT_TAGS = ['math','dp','greedy','graphs','ad_hoc','data_structures','segtree','sorting']
RESULT_PER_PAGE = 50

def generate_set():
    mn_tier = solved_ac_api.tier_2_lv(st.session_state.mn_tier)
    mx_tier = solved_ac_api.tier_2_lv(st.session_state.mx_tier)
    tags = tuple(st.session_state.selected)
    try:
        count = problem_searcher.search_problem(mn_tier=mn_tier, mx_tier=mx_tier,page=1,args=tags)['count']
        page = rand.randrange(1,ceil(count/RESULT_PER_PAGE)+1)
        data = problem_searcher.search_problem(mn_tier=mn_tier, mx_tier=mx_tier,page=page,args=tags)
        choices = rand.choices(data['items'],k=5)
        rand.shuffle(choices)
        st.session_state.problems = [solved_ac_api.Problem(c) for c in choices]
        for p in st.session_state.problems:
            p.show_problem()
    except ValueError as e:
        st.write(f"에러 발생, 입력 형식을 확인해주세요. 에러 메세지 : {str(e)}")
    
def toggle(tag):
    if not tag in st.session_state.selected:
        st.session_state.selected.add(tag)
    else:
        st.session_state.selected.remove(tag)

def plot_performance():
    try:
        df = data_manager.plot_performance(day2int(st.session_state.day1),day2int(st.session_state.day2))
        st.line_chart(data=df,x='day',y='solve_cnt',x_label='날짜',y_label="해결한 문제 수")
        st.line_chart(data=df,x='day',y='avg_level',x_label='날짜',y_label="해결한 문제 평균 난이도")
    except ValueError as e:
        st.write("날짜를 다시 입력해주세요")
def update_db():
    solved = st.session_state.solved
    cnt=len(solved.split())
    lv_sum = problem_searcher.problem_tier_sum(solved)
    data_manager.update_history(day2int(st.session_state.today),cnt,lv_sum/cnt)
def day2int(day:str):
    a,b,c = map(int,day.split('-'))
    return c+100*b+10000*a

if not "selected" in st.session_state:
    st.session_state.selected = set()
for tag in DEFAULT_TAGS:
    st.button(tag,key=f"{tag}_button",on_click=toggle,args=(tag,))
for tag in DEFAULT_TAGS:
    color = "#FFFFFF"
    if tag in st.session_state.selected:
        color = '#FF8AD0'
    st.markdown(f"""
        <style>
        .st-key-{f"{tag}_button"} button {{
            background-color: {color};
            color: black;
        }}
        </style>
    """, unsafe_allow_html=True)

st.session_state.mn_tier = st.text_input("랜디 최소 난이도 입력   (브론즈 1은 B1, 골드 5는 G5와 같이 입력해주세요)")
st.session_state.mx_tier = st.text_input("랜디 최고 난이도 입력   (브론즈 1은 B1, 골드 5는 G5와 같이 입력해주세요)")

st.button("문제 셋 생성하기",key="generate_set",on_click=generate_set)

try:
    st.session_state.day1 = st.text_input("퍼포먼스 시작일 입력(yyyy-mm-dd형식)")
    st.session_state.day2 = st.text_input("퍼포먼스 종료일 입력(yyyy-mm-dd형식)")
except ValueError as e:
    st.write("날짜를 다시 확인해주세요")

st.button("퍼포먼스 조회하기",key="plot_performance",on_click=plot_performance)

st.session_state.solved = st.text_input("해결한 문제 ,로 나눠서 입력")
st.session_state.today = st.text_input("오늘 날짜 입력(yyyy-mm-dd형식)")


try:
    st.button("문제 해결로 등록하기",key="update_db",on_click=update_db)
except KeyError as e:
    st.write("해결한 문제를 입력해주세요")
except ValueError as e:
    st.write("다시 입력해주세요")

st.divider()

df = pd.DataFrame(solved_ac_api.get_rest_api_data())
st.dataframe(df)