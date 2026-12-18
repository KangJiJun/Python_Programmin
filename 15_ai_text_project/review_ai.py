# AI 모듈
# - 파인 튜닝한 모델로 급식 리뷰를 긍정 / 부정으로 분류

import os
import streamlit as st
from transformers import pipeline

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.path.join(BASE_DIR, "model")

# ===========================================================
#  1. 준비하기
#  - @st.cache_resource : 모델을 처음 사용할 때 한 번만 불러오고,
#    이후에는 (재실행, 다른 세션에서도) 같은 객체를 재사용
# ===========================================================

@st.cache_resource(show_spinner="모델 불러오는 중...")
def get_classifier():
    return pipeline("text-classification", model=MODEL_DIR)
# Hello My favorite hobby is [MASK]
# [MASK] <---- 사용자 입력 넣으면 걍 확률 판별 <---- 개쌀먹 걍 일정 수치 정해놓고
# 예를 들어서 경계를 70%로 정해놓으면 뭐 70%이상이면 정답 아니면 오답 일케 하자 걍
#

# ===========================================================
#  2. 리뷰 분류
#  - classify() : 리뷰 한 건을 분류해서 (분류, 확률) 로 돌려줌
# ===========================================================

def classify(text):
    result = get_classifier()(text)[0]
    return result["label"], result["score"]      # 예) ("긍정", 0.81)
