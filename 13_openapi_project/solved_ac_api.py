import requests
import streamlit as st

TIER_COLORS = {
    "b": "#AD5600",
    "s": "#435F7A",
    "g": "#EC9A00",
    "p": "#27E2A4",
    "d": "#00B4FC",
    "r": "#FF0062"
}

def lv_2_tier(level):
    try:
        if not level:
            return "Unrated"
        t = (['b','s','g','p','d','r'])[(level - 1) // 5]
        n = 5 - (level - 1) % 5
        return f"{t}{n}"
    except:
        raise ValueError
def tier_2_lv(tier:str):
    if tier == "Unrated":
        return 0
    tier = tier.lower()
    try:
        return ['b','s','g','p','d','r'].index(tier[0]) * 5 + 6 - int(tier[1])
    except:
        raise ValueError

class Problem:
    def __init__(self,qry_ans:dict):
        try:
            self.id = qry_ans['problemId']
            self.title = qry_ans['titleKo']
            self.level = qry_ans['level']
            self.color = TIER_COLORS[lv_2_tier(self.level)[0]]
        except KeyError as e:
            print("Form of request is wrong. Check key again.")
    def show_problem(self):
        st.markdown(
            f"""
            <span>BOJ {self.id} : </span>
            <span style="color: {self.color}; font-size: 24px; font-weight: bold;">
                {self.title}({lv_2_tier(self.level).upper()})
            </span>
            """,
            unsafe_allow_html=True
        )

class AcAPI:
    def __init__(self):
        self.baseURL = "https://solved.ac/api/v3"
        self.endURL = ""
        self.baseHeader = {
            "Accept": "application/json",
            "x-solvedac-language": "ko"
        }
    def send_request(self,headers,params:dict):
        response = requests.get(self.baseURL+self.endURL,headers=headers,params=params)
        return response.json()
class ProblemSearcher(AcAPI):
    def __init__(self):
        super().__init__()
        self.endURL = "/search/problem"
    def search_problem(self, mn_tier:int, mx_tier:int, page:int ,args):
        if mn_tier > mx_tier:
            raise ValueError
        querystring = f"({' | '.join(f"#{x}" for x in args)}) *{lv_2_tier(mn_tier)}..{lv_2_tier(mx_tier)}"
        params = {
            "query":querystring,
            "page":page
        }
        response = self.send_request(self.baseHeader,params=params)
        return response
    def problem_tier_sum(self,problemIDs):
        querystring = f"({' | '.join(f"id:{id}" for id in problemIDs.split())})"
        print(querystring)
        params = {
            "query":querystring,
            "page":1
        }
        data = self.send_request(self.baseHeader,params=params)
        ans = 0
        for problem in data['items']:
            ans+=problem['level']
        return ans
if __name__=="__main__":
    for i in range(31):
        print(lv_2_tier(i),end=' ')
def get_rest_api_data():
    data = requests.get("https://rest-api-test-self.vercel.app/api/3").json()
    nw_data = [{'ID':d['id'],'EMAIL':d['email'],'ZIPCODE':d['address']['zipcode'],'LAT':d['address']['geo']['lat'],"LNG":d['address']['geo']['lng']} for d in data]
    return nw_data