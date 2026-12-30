import pandas as pd
import numpy as np
from viewdt import viewdt as vd

# ? 실습 1. 앞뒤를 미리 보고 첫인상 잡기
df = pd.read_csv("data/12_metro_compressor.csv")
print(df.head())
print(df.tail())
print(df.head(3))
print(df.tail(3))

# ? 실습 2. 표의 뼈대 읽기
df = pd.read_csv("data/12_metro_digital.csv")
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

# ? 실습 3. info로 결측까지 한 번에 보기
print(df.info())

df = pd.read_csv("data/12_metro_compressor.csv")
print(df.info())

# <class 'pandas.DataFrame'>
# RangeIndex: 200 entries, 0 to 199
# Data columns (total 7 columns):
#  #   Column  Non-Null Count  Dtype
# ---  ------  --------------  -----
#  0   측정시각    200 non-null    str
#  1   압축압력    200 non-null    float64
#  2   배출압력    200 non-null    float64
#  3   저장압력    200 non-null    float64
#  4   오일온도    199 non-null    float64
#  5   모터전류    200 non-null    float64
#  6   가동상태    200 non-null    str
# dtypes: float64(5), str(2)
# memory usage: 11.1 KB

# ? 실습 4. 통계 요약에서 이상 신호 찾기
print(df.describe())
#          압축압력    배출압력     저장압력     오일온도     모터전류
# count  200.000000  200.000000  200.000000  199.000000  200.000000
# mean     9.172200   -0.016950    9.171400   63.181910    2.060850
# std      0.583699    0.047173    0.582497    6.249822    2.196505
# min      8.130000   -0.030000    8.130000   50.100000    0.030000
# 25%      8.700000   -0.020000    8.697500   58.100000    0.040000
# 50%      9.175000   -0.020000    9.175000   62.900000    0.040000
# 75%      9.665000   -0.020000    9.655000   68.100000    3.812500
# max     10.220000    0.600000   10.220000   75.000000    6.190000

# * 평균과 한가운데 값이 어긋난 열 : 모터전류
cur = df["모터전류"].values
state = df["가동상태"].values

# print(cur[state == "가동"])
print(round(cur[state == "가동"].mean(), 2))
print(np.median(cur[state == "가동"]).round(2))

# print(cur[state == "정지"])
print(round(cur[state == "정지"].mean(), 2))
print(np.median(cur[state == "정지"]).round(2))


# ? 실습 5. 성격이 다른 두 파일 비교하기
df_com = pd.read_csv("data/12_metro_compressor.csv")
df_dig = pd.read_csv("data/12_metro_digital.csv")

print(df_com.shape, df_dig.shape)

print(df_com.info())
print(df_com.describe())

# <class 'pandas.DataFrame'>
# RangeIndex: 200 entries, 0 to 199
# Data columns (total 7 columns):
#  #   Column  Non-Null Count  Dtype
# ---  ------  --------------  -----
#  0   측정시각    200 non-null    str
#  1   압축압력    200 non-null    float64
#  2   배출압력    200 non-null    float64
#  3   저장압력    200 non-null    float64
#  4   오일온도    199 non-null    float64
#  5   모터전류    200 non-null    float64
#  6   가동상태    200 non-null    str
# dtypes: float64(5), str(2)
# memory usage: 11.1 KB

#          압축압력     배출압력  ...    오일온도     모터전류
# count  200.000000  200.000000  ...  199.000000  200.000000
# mean     9.172200   -0.016950  ...   63.181910    2.060850
# std      0.583699    0.047173  ...    6.249822    2.196505
# min      8.130000   -0.030000  ...   50.100000    0.030000
# 25%      8.700000   -0.020000  ...   58.100000    0.040000
# 50%      9.175000   -0.020000  ...   62.900000    0.040000
# 75%      9.665000   -0.020000  ...   68.100000    3.812500
# max     10.220000    0.600000  ...   75.000000    6.190000


print(df_dig.info())
print(df_dig.describe())
a = df_dig["저압스위치"].values
print(np.unique(a, return_counts=True))

# <class 'pandas.DataFrame'>
# RangeIndex: 120 entries, 0 to 119
# Data columns (total 4 columns):
#  #   Column  Non-Null Count  Dtype
# ---  ------  --------------  -----
#  0   측정시각    120 non-null    str
#  1   압축기     120 non-null    int64
#  2   타워      120 non-null    int64
#  3   저압스위치   120 non-null    int64
# dtypes: int64(3), str(1)
# memory usage: 3.9 KB

#          압축기         타워   저압스위치
# count  120.000000  120.000000  120.0
# mean     0.908333    0.933333    0.0
# std      0.289765    0.250490    0.0
# min      0.000000    0.000000    0.0
# 25%      1.000000    1.000000    0.0
# 50%      1.000000    1.000000    0.0
# 75%      1.000000    1.000000    0.0
# max      1.000000    1.000000    0.0


# ? 실습 6. 탐색 리포트 만들기
print("=====실습 6번=====")
df_small = pd.read_csv("data/12_metro_small.csv")
print(df_small.head())
print(df_small.shape)
print(df_small.info())
print(df_small.describe())
oil_temp = df_small["오일온도"].values
motor_amp = df_small["모터전류"].values

report = f"""==지하철 공기압축기 측정 기록===
형태    : {df_small.shape}
결측개수: {np.isnan(oil_temp).sum()}건 (오일온도)
이상 신호: 모터전류 평균 {motor_amp.mean()}이 중앙값 {np.median(motor_amp)}보다 눈에 띄게 높음
다음 할일: "가동상태"열에서 가동과 정지를 분류해서 따로 보기
"""

print(report)
