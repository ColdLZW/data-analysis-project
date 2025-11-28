import subprocess
import sys
import os

# 필요한 패키지 목록
required_packages = ["pandas", "matplotlib", "seaborn", "scikit-learn"]

# 각 패키지 설치 확인 후, 없으면 자동 설치
for pkg in required_packages:
    try:
        __import__(pkg)
    except ImportError:
        print("필요 패키지 설치중")
        subprocess.check_call([sys.executable, "-m", "pip", "install", pkg])

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import fetch_california_housing
import time

counter=1
#groupby
groupby_list = []
def groupby():
    global df
    global counter

    print("groupby 기준 열과 메소드 연산을 수행할 행을 선택하고 메소드를 입력해주세요(객체 이름은 result(숫자)로 저장됩니다.).: ")
    v1 = input('기준 행: ')
    v2 = input('연산 행: ')
    method = input('연산 메소드(): ')

    result_name =  f"result{counter}"
    if v1 in df.columns or v2 in df.columns:
        if method=='sum':
            result = df.groupby(v1)[v2].sum()
            print("groupby 결과")
            print(result)
            globals()[result_name] = result

        elif method=='mean':
            result = df.groupby(v1)[v2].mean()
            print("groupby 결과")
            print(result)
            globals()[result_name] = result

        elif method=='count':
            result = df.groupby(v1)[v2].count()
            print("groupby 결과")
            print(result)
            globals()[result_name] = result
        
        else:
            print('no method')
        counter+=1
        print("""
**groupby()는 데이터를 특정 열 기준으로 묶어서 그룹화한 뒤,
각 그룹에 대해 합계·평균·개수 등 집계 연산을 적용하는 기능입니다.**
""")
        time.sleep(4)
    else:
        print("INPUT ERROR NO Column Name!!")
        

#graph
def graph():
    global df
    graph = input("어떤 그래프를 그릴지 선택해 주세요(countplot, histplot, heatmap, grouped_bar): ")
    if graph == 'countplot':
        countplot()
    elif graph == 'histplot':
        histplot()
    elif graph == 'heatmap':
        heatmap()
    elif graph == 'grouped_bar':
        grouped_bar()
    else:
        print("INPUT ERROR 잘못된 그래프 이름입니다.")    


def countplot():
    global df
    print("사용할 데이터와, x축 을 알려주세요.")
    graph_data = input("사용할 데이터: ")
    x_graph = input("x축: ")

    if x_graph in df.columns:
        sns.countplot(data=df, x=x_graph)
        plt.show()
        print("""
            **countplot은 범주형 데이터의 각 항목 빈도(개수) 를 세어 막대그래프로 표현합니다.
            x나 y에 범주형 변수를 넣으면 seaborn이 내부적으로 value_counts()를 계산해 시각화합니다.**
        """)
        time.sleep(4)
    elif x_graph in globals().keys:
        sns.countplot(data=df, x=x_graph)
        plt.show()
        print("""
            **countplot은 범주형 데이터의 각 항목 빈도(개수) 를 세어 막대그래프로 표현합니다.
            x나 y에 범주형 변수를 넣으면 seaborn이 내부적으로 value_counts()를 계산해 시각화합니다.**
        """)
    else:
        print("INPUT ERROR 잘못된 입력입니다.")


def histplot():
    global df
    print("사용할 데이터와, x축, 몇 구간으로 나눌지 를 알려주세요")
    graph_data=input("사용할 데이터: ")
    x_graph = input("x축: ")
    bins = int(input("구간 수:"))

    if x_graph in df.columns:
        sns.histplot(data=df, x=x_graph, bins=bins, kde=True)
        plt.show()
        print(""" 
            **histplot은 연속형 데이터의 분포를 보기 위해 값을 여러 구간(bin)으로 나눠 개수를 세는 히스토그램입니다.
            seaborn이 내부적으로 numpy.histogram()을 사용해 각 구간(bin)별 빈도를 계산 후 그래프로 그립니다.**
        """)
        time.sleep(4)
        
    elif x_graph in globals().keys:
        sns.histplot(data=df, x=x_graph, bins=bins, kde=True)
        plt.show()
        print(""" 
            **histplot은 연속형 데이터의 분포를 보기 위해 값을 여러 구간(bin)으로 나눠 개수를 세는 히스토그램입니다.
            seaborn이 내부적으로 numpy.histogram()을 사용해 각 구간(bin)별 빈도를 계산 후 그래프로 그립니다.**
        """)
        time.sleep(4)
    else:
        print("INPUT ERROR 잘못된 입력입니다.")

def grouped_bar():
    global df
    print("사용할 groupby 변수를 입력해주세요: ")
    data = input("변수명: ")
    if data in globals():
        data = globals()[data]
        grouped_graph = input("그릴 그래프를 선택해주세요(barplot, histplot): ")
        if grouped_graph=='barplot':
            data.plot(kind='bar')
            plt.show()
        elif grouped_graph=='histplot':
            grouped_bins=input("구간 수: ")
            data.plot(kind='hist', bins=int(grouped_bins))
            plt.show()
    else:
        print("존재하지 않는 groupby 변수 입니다.")

def heatmap():
    global df
    corr = df.corr(numeric_only=True)
    sns.heatmap(data=corr, annot=True, cmap='coolwarm')
    plt.show()
    print("""
        **heatmap은 행과 열로 구성된 2차원 데이터의 값 크기를 색상으로 표현한 시각화입니다.
        보통 df.corr() 같은 상관계수 행렬을 입력받아, 각 셀의 값을 색상 강도로 나타냅니다.**
    """)
    time.sleep(4)


#결측치
def show_null():
    global df
    print("현재 결측치 상태 입니다->")
    print(df.isnull().sum())
    print()
    print("결측치를 처리할 열과 채울 데이터를 정하기 위해서 연산 메소드를 입력해주세요(입력은 int와 float만 가능)")
    column = input("열: ")
    if df[column].dtype == 'object':
        null_method = input("결측치 넣는 값: ")
        df[column].fillna(null_method)

    elif df[column].dtype == 'category':
        print('이 열의 자료형은 category입니다. 결측치 처리 보다 인코딩을 통해 새로운 열을 만들어 보세요.')
        df = pd.concat([df, pd.get_dummies(df[column], prefix=column)], axis=1)

    else:
        null_method = input("메소드: ")
        if column in df.columns:
            if null_method=='sum':
                df[column] = df[column].fillna(df[column].sum())

            elif null_method=='mean':
                df[column] = df[column].fillna(df[column].mean())

            elif null_method=='mode':
                df[column] = df[column].fillna(df[column].mode()[0])
            
            elif null_method=='median':
                df[column] = df[column].fillna(df[column].median())

            else:
                print('no method')


    print(df.isnull().sum())
    print("""
    fillna()는 데이터의 결측값(NaN)을 지정한 값이나 계산된 값으로 채워 넣는 함수입니다.
    즉, NaN을 그대로 두지 않고 평균/중앙값/최빈값/고정값 등으로 대체해 데이터 손실을 방지하는 원리로 작동합니다.
""")
    time.sleep(4)


#컬럼 보여주기
def show_column():
    global df22
    print("정보를 확인할 컬럼을 입력하세요.")
    show_c = input("컬럼 명: ")
    print(df[show_c])



def quiz():
    print("""모든 데이터 분석 횟수를 사용했습니다. 지금 부터는 퀴즈 게임을 시작합니다.
          총 7개의 퀴즈가 있고, 그 중 4개를 맞출 시 성공하게 됩니다.""")
    while True:
        time.sleep(2)
        if data_choice=='1':
            k_quiz()
            break
        elif data_choice=='2':
            t_quiz()
            break


def k_quiz():
    quiz_num=0
    print("groupby()는 데이터를 특정 열 기준으로 묶어서 각 그룹별로 합계나 평균을 계산할 수 있다.")
    user_answer=input("정답: ")
    if user_answer=='O':
        print("정답!")
        quiz_num+=1
    else:
        print("오답..")

    print("histplot은 범주형 데이터의 빈도(개수)를 보여주는 그래프이다.")
    user_answer=input("정답: ")
    if user_answer=='X':
        print("정답!")
        quiz_num+=1
    else:
        print("오답..")

    print("fillna() 함수를 사용하면 NaN 값을 평균, 중앙값, 0 등으로 대체할 수 있다.")
    user_answer=input("정답: ")
    if user_answer=='O':
        print("정답!")
        quiz_num+=1
    else:
        print("오답..")
    
    print("Series는 여러 열(column)을 가지는 2차원 구조이고, DataFrame은 하나의 열만 가진 1차원 구조이다.")
    user_answer=input("정답: ")
    if user_answer=='X':
        print("정답!")
        quiz_num+=1
    else:
        print("오답..")
    
    print("캘리포니아 주택 데이터에서 MedInc(중간 소득)과 MedHouseVal(중간 주택가격)은 양의 상관관계를 가진다.")
    user_answer=input("정답: ")
    if user_answer=='O':
        print("정답!")
        quiz_num+=1
    else:
        print("오답..")
    
    print("ocean_proximity가 'INLAND'인 지역이 평균 주택가격이 가장 높다.")
    user_answer=input("정답: ")
    if user_answer=='X':
        print("정답!")
        quiz_num+=1
    else:
        print("오답..")

    print("캘리포니아 데이터셋의 결측치는 대부분 주택 가격(MedHouseVal) 열에 존재한다.")
    user_answer=input("정답: ")
    if user_answer=='X':
        print("정답!")
        quiz_num+=1
    else:
        print("오답..")

    if quiz_num>=4:
        print("성공!!!")
    else:
        print("실패.....")


def t_quiz():
    quiz_num=0
    print("groupby()는 데이터를 특정 열 기준으로 묶어서 각 그룹별로 합계나 평균을 계산할 수 있다.")
    user_answer=input("정답: ")
    if user_answer=='O':
        print("정답!")
        quiz_num+=1
    else:
        print("오답..")

    print("histplot은 범주형 데이터의 빈도(개수)를 보여주는 그래프이다.")
    user_answer=input("정답: ")
    if user_answer=='X':
        print("정답!")
        quiz_num+=1
    else:
        print("오답..")

    print("fillna() 함수를 사용하면 NaN 값을 평균, 중앙값, 0 등으로 대체할 수 있다.")
    user_answer=input("정답: ")
    if user_answer=='O':
        print("정답!")
        quiz_num+=1
    else:
        print("오답..")
    
    print("Series는 여러 열(column)을 가지는 2차원 구조이고, DataFrame은 하나의 열만 가진 1차원 구조이다.")
    user_answer=input("정답: ")
    if user_answer=='X':
        print("정답!")
        quiz_num+=1
    else:
        print("오답..")
    
    print("타이타닉 데이터에서 sex와 survived 간에는 강한 상관관계가 있다.")
    user_answer=input("정답: ")
    if user_answer=='O':
        print("정답!")
        quiz_num+=1
    else:
        print("오답..")
    
    print("타이타닉 데이터의 age 열에는 결측치가 존재하지 않는다.")
    user_answer=input("정답: ")
    if user_answer=='X':
        print("정답!")
        quiz_num+=1
    else:
        print("오답..")

    print("타이타닉 데이터에서 평균 운임(fare)은 클래스(class)가 높을수록 낮아진다.")
    user_answer=input("정답: ")
    if user_answer=='X':
        print("정답!")
        quiz_num+=1
    else:
        print("오답..")

    if quiz_num>=4:
        print("성공!!!")
    else:
        print("실패.....")

base_path = os.path.dirname(__file__)
data_folder = os.path.join(base_path, "data")
os.makedirs(data_folder, exist_ok=True)


#시작
print("""
데이터 분석 게임 입니다. 
총 10개의 데이터 분석 기회를 갖고 있고, 10번의 분석이 끝나면 7개의 퀴즈를 맞추게 됩니다.
2개의 데이터 중에서 선택해 주세요""")
print("1. kerifornia houese_val.data")
print("2. titanic.data")

base_path = os.path.dirname(__file__)
data_folder = os.path.join(base_path, 'data')

while True:
    data_choice = input("데이터 선택: ")
    if data_choice == '1':
        df = pd.read_csv(os.path.join(data_folder, "california.csv"))
        print(df.info())
        break
    elif data_choice == '2' :
        df = pd.read_csv(os.path.join(data_folder, "titanic.csv"))
        print(df.info())
        break
    else:
        print("INPUT ERROR RETRY!!!")
print("잠시 후 데이터분석 화면으로 넘어갑니다!!")
print("------------------------------------------------------")

#main
time.sleep(3)
Q_cnt=10
while True:
    user_choice = input("groupby, graph, 결측치 처리, 컬럼 보기 중에 골라주세요(바로 퀴즈를 원하면 퀴즈 풀기): ")
    if user_choice == 'groupby':
        groupby()
        print("-----저장된 groupby 변수-----")
        for i in range(1, counter):
            print(f'result{i}', end=' ')
        print()
        Q_cnt-=1
        print(f'남은 질문 횟수: {Q_cnt}')
        if Q_cnt==0:
            quiz()
            break
    elif user_choice == 'graph':
        graph()
        print("-----저장된 groupby 변수-----")
        for i in range(1, counter):
            print(f'result{i}', end=' ')
        print()
        Q_cnt-=1
        print(f'남은 질문 횟수: {Q_cnt}')
        if Q_cnt==0:
            quiz()
            break
    elif user_choice == '결측치 처리':
        show_null()
        print("-----저장된 groupby 변수-----")
        for i in range(1, counter):
            print(f'result{i}', end=' ')
        print()
        Q_cnt-=1
        print(f'남은 질문 횟수: {Q_cnt}')
        if Q_cnt==0:
            quiz()
            break
    elif user_choice == '컬럼 보기':
        show_column()
        print("-----저장된 groupby 변수-----")
        for i in range(1, counter):
            print(f'result{i}', end=' ')
        print()
        Q_cnt-=1
        print(f'남은 질문 횟수: {Q_cnt}')
        if Q_cnt==0:
            quiz()
            break
    elif user_choice=='퀴즈 풀기':
        quiz()
        break
    else:
        print('INPUT ERROR RETRY!!')