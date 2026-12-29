# ! 수업

import numpy as np

# z-score를 이용한 종합 이상 점수 구하기
data = np.genfromtxt(
    "data/11_hydraulic_cooler.csv",
    delimiter=",",
    skip_header=1,
    usecols=(1, 3, 4),
    encoding="utf-8",
).T  # ? 역행렬 적용

m = np.nanmean(data, axis=1, keepdims=True)
s = np.nanstd(data, axis=1, keepdims=True)
z = np.abs((data - m) / s)
# print(z)

score = np.sum(z, axis=0)
# print(score)  # [[-1.57 -3.03 -4.6  -3.17 -1.53  0.  ]]

print(np.argmax(score))


# ! 11_02 실습 1. 결측 확인하고 결측 제외 통계 내기
#
# 1. CSV에서 진동 열만 불러오세요. 빈칸은 NaN으로 처리하세요.
# 2. 진동값이 누락된 사이클 수를 세세요.
# 3. 결측 건수를 전체 사이클 수로 나누어 결측 비율을 구하세요.
# 4. 결측값을 제외한 나머지 진동값의 평균을 구하세요.
# 5. 결측 건수, 결측 비율, 결측 제외 평균, 일반 평균을 한 줄씩 출력하세요.
#    비율은 소수 둘째 자리, 결측 제외 평균은 소수 셋째 자리까지 표시하세요.
#    두 평균이 어떻게 다른지 확인하세요.
#
# 예상 결과
# 6
# 0.12
# 0.566
# nan

file_path = "data/11_hydraulic_cooler.csv"

vib = np.genfromtxt(
    file_path, delimiter=",", skip_header=1, usecols=2, encoding="utf-8"
)

# print(np.isnan(vib))
print(f"""진동값이 누락된 사이클 수: {np.isnan(vib).sum()}
결측 비율: {np.isnan(vib).mean()}
결측값을 제외한 나머지 진동값의 평균: {round(np.nanmean(vib),3)}
일반 평균: {vib.mean()}
""")


#! 11_02 실습 2. IQR로 이상치 찾기
#
# 1. CSV에서 온도 열만 불러오세요.
# 2. 온도의 25백분위수(Q1)와 75백분위수(Q3)를 한 번에 구하세요.
# 3. 사분위범위(IQR)는 Q3에서 Q1을 뺀 값입니다. Q3에 IQR의 1.5배를 더해 상한을 구하세요.
# 4. 상한을 초과한 온도만 측정 순서대로 골라내세요. 같은 값도 측정 횟수만큼 남기세요.
# 5. 상한, 상한을 초과한 온도 배열, 해당 건수를 차례로 출력하세요.
#    상한은 출력할 때만 소수 둘째 자리까지 반올림하세요.
#
# 예상 결과
# 37.5
# [38.9 57.8 57.8 57.8 57.9]
# 5

temp = np.genfromtxt(
    file_path, delimiter=",", skip_header=1, usecols=1, encoding="utf-8"
)

q1, q3 = np.percentile(temp, [25, 75])
iqr = q3 - q1
upper = q3 + 1.5 * iqr
print(f"""상한:, {round(upper, 1)}
상한을 초과한 온도 배열: {temp[temp > upper]}
해당 건수: {temp[temp > upper].size}
""")


#! 11_02 실습 3. z-score로 이상 시점 찾기
#
# 1. CSV에서 시점과 온도 열을 불러오세요.
# 2. 전체 온도의 평균과 표준편차를 구하세요.
# 3. 각 온도에서 평균을 뺀 값을 표준편차로 나누어 z-score를 구하세요.
# 4. z-score의 절댓값이 2를 초과하는 사이클 번호를 출력하세요.
# 5. 전체 z-score의 절댓값 중 가장 큰 값을 소수 둘째 자리까지 출력하세요.
#
# 예상 결과
# [47 48 49 50]
# 3.39

time = np.genfromtxt(
    file_path, delimiter=",", skip_header=1, usecols=0, encoding="utf-8"
)

m, s = temp.mean(), temp.std()
z = (temp - m) / s
print(f"""z-score의 절댓값이 2를 초과하는 사이클 번호: {time[abs(z) > 2]}
전체 z-score의 절댓값 중 가장 큰 값: {round(abs(z).max(), 2)}
""")


#! 11_02 실습 4. 3시그마 경보 판정하기
#
# 1. CSV에서 시점과 온도 열을 불러오세요.
# 2. 전체 온도의 평균과 표준편차를 구하세요.
# 3. 평균에 표준편차의 3배를 더해 3시그마 상한을 구하세요.
# 4. 온도가 상한을 초과한 사이클 번호를 찾으세요.
# 5. 상한은 소수 둘째 자리까지 출력하고 다음 줄에 사이클 번호를 출력하세요.
#    실습 3에서 찾은 사이클과 비교하세요.
#
# 예상 결과
# 55.58
# [47 48 49 50]

upper = m + 3 * s
print(f"""3시그마 상한: {round(upper, 2)}
온도가 상한을 초과한 사이클 번호: {time[temp > upper]}
""")


#! 11_02 실습 5. 센서 간 상관관계 확인하기
#
# 1. CSV에서 온도와 냉각효율 열을 불러오세요.
# 2. 두 센서의 측정값으로 피어슨 상관계수 행렬을 구하세요.
# 3. 행렬에서 온도와 냉각효율 사이의 상관계수 하나를 꺼내세요.
# 4. 상관계수를 소수 둘째 자리까지 출력하세요.
# 5. 부호와 절댓값을 바탕으로 두 센서 사이의 선형 관계가 어느 방향으로 얼마나 강한지 설명하세요.
#
# 예상 결과
# -0.99

print("\n실습5=====")

temp = np.genfromtxt(
    "data/11_hydraulic_cooler.csv",
    delimiter=",",
    skip_header=1,
    usecols=1,
    encoding="utf-8",
)

cool_eff = np.genfromtxt(
    "data/11_hydraulic_cooler.csv",
    delimiter=",",
    skip_header=1,
    usecols=3,
    encoding="utf-8",
)

print(round(np.corrcoef(temp, cool_eff)[0, 1], 2))


#! 11_02 실습 6. 센서별 통계 한 번에 구하기
#
# 1. CSV에서 온도, 진동, 냉각효율, 냉각출력 열을 불러오세요.
# 2. 위 순서대로 센서별 배열을 쌓아 형태를 출력하세요. 행은 센서, 열은 시점입니다.
# 3. 센서별로 결측값을 제외한 평균을 한 번에 구하세요.
# 4. 같은 방향으로 결측값을 제외한 표준편차도 한 번에 구하세요.
# 5. 평균과 표준편차를 소수 첫째 자리까지 반올림해 한 줄씩 출력하세요.
#    두 배열에 각각 센서 4개의 결과가 담겼는지 확인하세요.
#
# 예상 결과
# (4, 50)
# [37.7  0.6 44.7 57.7]
# [6.  0.1 7.6 1.6]

print("\n실습6=====")

temp, vib, cool_eff, cool_out = np.genfromtxt(
    "data/11_hydraulic_cooler.csv",
    delimiter=",",
    skip_header=1,
    usecols=(1, 2, 3, 4),
    encoding="utf-8",
    unpack=True,
)

data = np.stack([temp, vib, cool_eff, cool_out])
print(data.shape)
m = np.nanmean(data, axis=1)
print(np.round(m, 1))
s = np.nanstd(data, axis=1)
print(np.round(s, 1))


#! 11_02 실습 7. 변화 시작 시점 찾기
#
# 1. CSV에서 시점과 온도 열을 불러오세요.
# 2. 전체 온도의 평균을 구하세요.
# 3. 각 온도에서 전체 평균을 뺀 뒤, 이 편차를 첫 사이클부터 순서대로 누적해 더하세요.
# 4. 누적합이 가장 작은 사이클의 번호와 누적합을 한 줄에 출력하세요.
#    누적합은 소수 첫째 자리까지 표시하세요.
# 5. 누적합 최저점 바로 다음 사이클을 온도 상승의 시작 후보로 보세요.
#    이 후보와 실습 3, 4에서 처음 경보가 발생한 사이클을 비교하세요.
#
# 예상 결과
# 45 -81.7
#
# 비교할 시점은 누적합 최저점 45번, 변화 시작 후보 46번, 첫 경보 47번입니다.

print("\n실습7=====")

cs = np.cumsum(temp - temp.mean())
cs_min_idx = np.argmin(cs)
print(time[cs_min_idx].astype(int), round(cs[cs_min_idx], 1))
print(
    f"비교할 시점은 누적합 최저점 {time[cs_min_idx].astype(int)}번, 변화 시작 후보 {time[cs_min_idx].astype(int)+1}번, 첫 경보 {time[temp > upper][0].astype(int)}번입니다."
)


#! 11_02 실습 8. 종합 이상 점수로 정비 우선순위 정하기
#
# 1. CSV에서 시점, 온도, 냉각효율, 상태 열을 불러오세요. 상태 0은 정상, 1은 고장 임박입니다.
# 2. 온도와 냉각효율의 z-score를 센서별로 구하고 각각 절댓값을 취하세요.
# 3. 같은 시점의 두 절댓값을 더해 종합 이상 점수를 구하세요.
#    최고 점수의 사이클 번호와 점수를 출력하세요. 점수는 소수 둘째 자리까지 표시하세요.
# 4. 온도가 높은 순으로 상위 3개 사이클 번호를 출력하세요.
#    온도가 같으면 더 최근의 사이클을 우선하세요.
# 5. 상태가 1인 사이클 번호를 시간순으로 출력하세요. 최고 점수를 받은 사이클과
#    온도 상위 3개 사이클이 각각 이 구간에 포함되는지 확인하세요.
#
# 예상 결과
# 50 6.77
# [50 49 48]
# [47 48 49 50]

data = np.genfromtxt(
    "data/11_hydraulic_cooler.csv",
    delimiter=",",
    skip_header=1,
    usecols=(0, 1, 3, 5),
    encoding="utf-8",
).T

time = data[0].astype(int)
temp = data[1]
cool_eff = data[2]
status = data[3].astype(int)

m = np.nanmean(data, axis=1, keepdims=True)
s = np.nanstd(data, axis=1, keepdims=True)
z = abs((data - m) / s)

z_tempcool = z[1] + z[2]
max_idx = np.argmax(z_tempcool)

htemp_idx = np.argsort(temp, kind="stable")[::-1][:3]


print(f"""
온도의 z-score: {z[1]} \n
냉각효율의 z-score: {z[2]} \n
종합 이상 점수: {z_tempcool} \n
최고 점수의 사이클 번호와 점수: {time[max_idx]} {round(z_tempcool[max_idx],2)}
온도가 높은 순으로 상위 3개 사이클 번호: {time[htemp_idx]}
상태가 1인 사이클 번호: {time[status == 1]}
""")


# ? 실습 8번 다른 풀이
temp, vib, cool_eff, cool_out = np.genfromtxt(
    "data/11_hydraulic_cooler.csv",
    delimiter=",",
    skip_header=1,
    usecols=(1, 2, 3, 4),
    encoding="utf-8",
    unpack=True,
)

data = np.stack([temp, cool_eff, status])
data_mean = np.nanmean(data, axis=1, keepdims=True)
data_std = np.nanstd(data, axis=1, keepdims=True)

abs_z = np.abs((data - data_mean) / data_std)
total_z = abs_z.sum(axis=0)
max_z_idx = total_z.argmax()

print(time[max_z_idx].astype(int), np.round(total_z[max_z_idx], 2))

print(time[np.argsort(temp, kind="stable")[::-1][:3]])
print(time[status == 1])
