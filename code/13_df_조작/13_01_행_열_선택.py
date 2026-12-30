import pandas as pd
import numpy as np
from viewdt import viewdt as vd

# 정렬
df = pd.read_csv("data/13_diecasting_small.csv")

sorted = df.sort_values("형체력", ascending=False)
print(sorted)
print(sorted.index[:4].tolist())  # [22, 17, 27, 12]   이름표가 뒤죽박죽

print("\n\n")

# 정렬된 것에 번호를 0부터 다시 붙임
reindexed = sorted.reset_index(
    drop=True
)  # drop=True 를 빼면 옛 이름표가 index 라는 열로 남는다
print(reindexed)
print(reindexed.index[:4].tolist())  # [0, 1, 2, 3]

print(reindexed.loc[0, "샷"], reindexed.iloc[0]["샷"])  # 23 23   다시 같아짐


# ? 실습 1. 열 골라 꺼내기
df = pd.read_csv("data/13_diecasting_small.csv")
df_1d = df["형체력"]
print(df_1d.head(3))

df_2d = df[["형체력", "실린더압력"]]
print(df_2d.head(3))

print("\n\n")

# ? 실습 2. 라벨과 번호로 행 골라내기
print("=====================실습2")
print(df.loc[0], "\n\n", df.loc[0, "샷"], "\n\n")
print(df.iloc[0], "\n\n", df.iloc[0]["샷"], "\n\n")

print("=====================실습2 : 정렬")
sorted = df.sort_values("형체력", ascending=False)
print(sorted)
print(sorted.loc[0], "\n\n", sorted.loc[0, "샷"], "\n\n")
print(sorted.iloc[0], "\n\n", sorted.iloc[0]["샷"], "\n\n")

# ? 실습 3. 행과 열을 함께 잘라내기
print("=====================실습3")
print(df.columns)
print(list(df.columns))

print(df.loc[:4, ["실린더압력", "형체력"]])
print(df.loc[:4, ["실린더압력", "형체력"]].shape)

print(df.iloc[:5, [2, 6]])
print(df.iloc[:5, [2, 6]].shape)


# ? 실습 4. 필요한 구간만 뽑아내기
print("=====================실습4")
df = pd.read_csv("data/13_diecasting_shot.csv")
print(df.shape)
print(list(df.columns))

print(df.loc[0:9, ["설비ID", "비스킷두께", "품질등급"]])
print("\n")
print(df.iloc[-5:, [1, 5, 7]])
print(df.tail(5))
print(df.iloc[-5:])
