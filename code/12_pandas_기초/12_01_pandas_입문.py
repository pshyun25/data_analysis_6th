import pandas as pd
from viewdt import viewdt as vd

# ? 실습 1번. 설비 센서 파일 불러와 확인하기
df = pd.read_csv("data/12_metro_compressor.csv")
print(df.shape)
print(df.head())  # 앞줄 5개만 보여줌

# ? 실습 2번. 필요한 열만 이름으로 골라 읽기
df_ = pd.read_csv(
    "data/12_metro_compressor.csv",
    usecols=["측정시각", "오일온도", "모터전류"],
)
print(df_.shape)

part = pd.read_csv("data/12_metro_compressor.csv", nrows=20)
print(part.shape)

# ? 실습 3. 구분자와 인코딩 맞춰 읽기
df_semicol = pd.read_csv("data/12_metro_compressor_semicolon.csv")
print(df_semicol.shape)
print(df_semicol)

df = pd.read_csv("data/12_metro_compressor_semicolon.csv", sep=";")
print(df.shape)
print(df)

# ? 실습 4. 옵션을 한 번에 적용해 읽기
df = pd.read_csv(
    "data/12_metro_compressor_semicolon.csv",
    sep=";",
    nrows=50,
    usecols=["측정시각", "오일온도", "모터전류"],
)
print(df)
print(df.shape)
