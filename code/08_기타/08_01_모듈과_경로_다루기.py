import math
from math import sqrt, ceil
import math as m

import random

import datetime as dt
import os

result = math.sqrt(16)
print(result)

now = dt.datetime.now()
print(now)
print(type(now))

print(os.getcwd())
print(os.listdir())  # 터미널 창에 ls 입력하는 것과 같음
print(os.listdir("practice"))

# 경로 만들 때
"data" + "/" + "08_press.csv"  # <= 이렇게 직접 붙이지 말고
os.path.join(
    "data", "08_press.csv"
)  # <= 이렇게 사용하기(mac과 window의 경로에서 각각 슬래쉬와 역슬래쉬로 다르게 사용함)

path = os.path.join("data", "08_press.csv")
if os.path.exists(path):
    print("파일 있음", path)


# ? 08_01 실습 1. import 세 방식으로 모듈 가져오기
#
# math 모듈의 sqrt(16)과 ceil(4.2)를 다음 세 방식으로 호출하세요.
#
# 1. import로 모듈 전체를 가져와 모듈명을 붙여 호출하세요.
# 2. from ... import로 두 함수만 가져와 모듈명 없이 호출하세요.
# 3. import ... as로 모듈에 별명을 붙이고 그 별명으로 호출하세요.
# 4. 각 방식의 결과를 한 줄씩 출력하고 세 결과가 같은지 확인하세요.
#
# 예상 결과
# 4.0 5
# 4.0 5
# 4.0 5

print(math.sqrt(16), math.ceil(4.2))
print(sqrt(16), ceil(4.2))
print(m.sqrt(16), m.ceil(4.2))


# ? 08_01 실습 2. 표준 라이브러리로 센서값 만들기
#
# 1. random과 math 모듈을 가져오세요.
# 2. randint로 1 이상 100 이하의 무작위 정수 하나를 만들어 출력하세요.
# 3. math 모듈로 방금 만든 정수의 제곱근을 구해 출력하세요.
# 4. 여러 번 실행해 센서값과 제곱근이 어떻게 달라지는지 확인하세요.
#
# 예상 결과
# 첫 줄에는 1~100 사이의 정수, 둘째 줄에는 그 수의 제곱근이 출력됩니다.

num = random.randint(1, 100)
print(num)
print(sqrt(num))

i = 1
while i <= 10:
    num = random.randint(1, 100)
    print(f"{i}번째: {num}의 제곱근은 {sqrt(num)}")
    i += 1

# ? 08_01 실습 3. os로 폴더 목록 살펴보기
#
# 1. os 모듈을 가져오세요.
# 2. getcwd로 현재 작업 폴더의 경로를 출력하세요.
# 3. listdir로 data 폴더의 항목 목록을 가져와 변수에 저장하세요.
# 4. for문으로 모든 항목의 이름을 하나씩 출력하세요.
#    이어서 이름이 .csv로 끝나는 항목만 다시 출력하세요.
#
# 예상 결과
# 현재 작업 경로, data 폴더의 전체 목록, .csv 파일 목록 순으로 출력됩니다.

print(os.getcwd())

files = os.listdir("data")
for name in files:
    if name.endswith(".csv"):
        print(name)


# ? 08_01 실습 4. os로 파일 존재 확인하기
#
# 1. os 모듈을 가져오세요.
# 2. os.path.join으로 폴더명 "data"와 파일명 "08_press.csv"를 연결하세요.
# 3. os.path.exists로 해당 경로가 존재하는지 확인하고 결과를 출력하세요.
# 4. if문으로 결과에 따라 "파일 있음" 또는 "파일 없음"을 출력하세요.
#
# 예상 결과
# 파일이 있으면 첫 줄에 True, 둘째 줄에 "파일 있음"이 출력됩니다.
# 파일이 없으면 첫 줄에 False, 둘째 줄에 "파일 없음"이 출력됩니다.

path = os.path.join("data", "08_press.csv")
print(os.path.exists(path))
if os.path.exists(path):
    print("파일 있음")
else:
    print("파일 없음")

# ? 08_01 실습 5. datetime으로 점검 기록 남기기
#
# 1. os와 datetime 모듈을 가져오세요.
# 2. listdir로 data 폴더의 전체 항목 수를 구하세요.
# 3. datetime.datetime.now()로 현재 시각을 구해 변수에 저장하세요.
# 4. f-string으로 항목 수와 점검 시각을 한 줄에 출력하세요.
#
# 출력 형식
# 항목 N개, 점검 시각 YYYY-MM-DD HH:MM:SS.ffffff

files = os.listdir("data")
print(len(files))
time = dt.datetime.now()
print(f"항목 {len(files)}개, 점검 시각 {time}")

# ? 08_01 실습 6. 폴더에서 csv 파일만 골라내기
#
# 1. os 모듈을 가져오고 listdir로 data 폴더의 목록을 구하세요.
# 2. 빈 리스트를 만들고 for문과 if문으로 .csv로 끝나는 이름만 모으세요.
# 3. 모은 파일마다 os.path.join으로 폴더명과 파일명을 연결하세요.
# 4. 첫 줄에 [CSV]를 출력하고, 다음 줄부터 각 경로 앞에 -를 붙여 출력하세요.
#
# 출력 예시
# [CSV]
#  - data/08_press.csv
#  - data/09_ict_inspection.csv

files = os.listdir("data")
csv_list = []

for file in files:
    if file.endswith(".csv"):
        csv_list.append(file)
print(csv_list)

print("[CSV]")
for i in csv_list:
    i = os.path.join("data", i)
    print(" - " + i)

# 다른 풀이
files = os.listdir("data")
print("[CSV]")
for file in files:
    if file.endswith(".csv"):
        path = os.path.join("data", file)
        print(f" - {path}")
