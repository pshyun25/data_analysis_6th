# ! 10_02 실습 1. 특정 구간 꺼내기
#
# 1. 아래 배열에는 19~28회에 측정한 회전수 10개가 들어 있습니다.
# 2. 첫 값과 마지막 값을 한 줄에 출력하세요. 마지막 값은 배열 길이를 세지 않고 찾으세요.
# 3. 배열의 두 번째 값부터 네 번째 값까지 연속한 세 값을 출력하세요.
# 4. 첫 값부터 한 칸씩 건너뛰며 선택한 다섯 값을 출력하세요.
#
# 예상 결과
# 4603 4603
# [4603   58 4603]
# [4603   58 4603 4603 1217]

import numpy as np

rpm = np.array(
    [
        4603,
        4603,
        58,
        4603,
        4603,
        1216,
        4603,
        4603,
        1217,
        4603,
    ]
)

print(rpm[0], rpm[-1])
print(rpm[1:4])
print(rpm[::2])

#! 10_02 실습 2. 한 시점과 한 센서 따로 꺼내기
#
# 1. 표의 각 행은 1회, 21회, 24회, 38회 측정 기록입니다. 열 순서는 회전수, 토크입니다.
# 2. 표의 세 번째 행에 있는 두 값을 함께 꺼내세요.
# 3. 모든 행에서 회전수만 꺼내세요.
# 4. 모든 행에서 토크만 꺼내세요.
# 5. 세 결과를 차례로 출력하고 한 행과 한 열을 선택하는 방법을 비교하세요.
#
# 예상 결과
# [1216    1]
# [4603   58 1216 4967]
# [ 2  5  1 21]

data = np.array(
    [
        [4603, 2],
        [58, 5],
        [1216, 1],
        [4967, 21],
    ]
)

print(data[2])
print(data[:, 0])
print(data[:, 1])


#!! 10_02 실습 3. 회전수를 0과 1 사이로 맞추기
#
# 1. 아래 배열에는 19~28회의 회전수 10개가 들어 있습니다.
# 2. 이 구간의 최솟값과 최댓값을 각각 구하세요.
# 3. 모든 측정값에서 최솟값을 빼세요.
# 4. 그 결과를 최댓값과 최솟값의 차이로 나누세요.
# 5. 소수 둘째 자리까지 반올림해 출력하고 0과 1이 모두 포함되는지 확인하세요.
#
# 예상 결과
# [1.   1.   0.   1.   1.   0.25 1.   1.   0.26 1.  ]

rpm = np.array(
    [
        4603,
        4603,
        58,
        4603,
        4603,
        1216,
        4603,
        4603,
        1217,
        4603,
    ]
)

rpm_min = min(rpm)  # ? 또는 rpm.min()
rpm_max = max(rpm)
result = (rpm - rpm_min) / (rpm_max - rpm_min)
print(np.round(result, 2))  # ? 소수점 둘째 자리까지 나타내기

# ! 수업
vals = np.array([70, 95, 71, 88, 73])
bool_arr = vals > 85
print(bool_arr)  # ? False True F T F <- 불리언 배열
print(vals[bool_arr])  #! <- 불리언 트루 인덱스만 vals에서 값 가져옴
print(np.where(bool_arr, 1, 0))  #! 조건, 트루는 1로, 펄스는 0으로 출력


#! 10_02 실습 4. 저회전 이상 시점 걸러내기
#
# 1. 두 배열은 31~40회의 회전수와 전류입니다. 같은 위치의 값은 같은 회차의 기록입니다.
# 2. 회전수가 2000 미만인 시점을 불리언 배열로 나타내세요.
# 3. 회전수가 2000 미만이거나 전류가 25를 초과하는 시점을 다른 불리언 배열로 나타내세요.
# 4. 각 조건에 대해 불리언 배열과 조건을 만족한 시점의 개수를 출력하세요.
# 5. 각 조건을 만족한 시점이 전체 10회에서 차지하는 비율을 백분율로 출력하세요.
#
# 예상 결과
# [False False  True False False False False False False False]
# 1 10.0
# [False False  True False False  True False  True False False]
# 3 30.0
#
# 각 배열 아래의 두 숫자는 차례로 건수와 백분율(%)입니다.

rpm = np.array(
    [
        4603,
        4603,
        1241,
        4603,
        4603,
        3143,
        4603,
        4967,
        4603,
        4987,
    ]
)

amp = np.array(
    [
        18.48,
        18.48,
        36.33,
        15.03,
        19.17,
        46.43,
        17.09,
        40.92,
        18.45,
        20.85,
    ]
)

condition1 = rpm < 2000
print(condition1)
print(condition1.sum(), condition1.mean() * 100)

condition2 = (rpm < 2000) | (amp > 25)
print(condition2)
print(condition2.sum(), condition2.mean() * 100)
# ? np.mean() : True(1값)의 개수 / 전체 개수


#! 10_02 실습 5. 조건에 걸린 시점의 개수와 비율 세기
#
# 1. 아래 배열에는 1~10회에 측정한 토크가 들어 있습니다.
# 2. 각 토크가 10을 초과하는지 판단해 불리언 배열을 만드세요.
# 3. 불리언 배열의 합으로 조건을 만족한 시점의 개수를 구하세요.
# 4. 같은 배열의 평균으로 전체 10회 중 조건을 만족한 비율을 구하세요.
# 5. 개수와 비율을 차례로 출력하세요. 비율은 0과 1 사이의 값으로 표시하세요.
#    합과 평균을 구할 때 True가 어떤 숫자로 계산되는지 확인하세요.
#
# 예상 결과
# 2
# 0.2

tq = np.array([2, 2, 21, 2, 3, 2, 2, 3, 2, 147])
bool_arr = tq > 10
print(bool_arr.sum(), bool_arr.mean())


#! 10_02 실습 6. 센서별 평균과 표준편차 구하기
#
# 1. 각 행은 1회, 3회, 10회, 21회 측정 기록입니다. 열 순서는 회전수, 토크입니다.
# 2. 네 번의 측정에 대해 센서별 평균이 나오도록 계산 방향을 지정하세요.
# 3. 같은 방향으로 센서별 표준편차를 구하세요. NumPy 기본값(ddof=0)을 사용하세요.
# 4. 평균과 표준편차를 소수 첫째 자리까지 반올림해 한 줄씩 출력하세요.
# 5. 각 결과에 값이 두 개씩 나오는 이유를 설명하세요.
#
# 예상 결과
# [3315.    43.8]
# [1942.7   60. ]

data = np.array(
    [
        [4603, 2],
        [4967, 21],
        [3632, 147],
        [58, 5],
    ]
)

print(np.round(data.mean(axis=0), 1))
print(np.round(data.std(axis=0), 1))


#! 10_02 실습 7. 파일에서 회전수를 불러와 통계 내기
#
# 1. file_path가 가리키는 CSV에서 첫 줄의 열 이름을 건너뛰고 회전수 열만 불러오세요.
# 2. 전체 회전수의 평균을 구하세요.
# 3. 표준편차를 구하세요. NumPy 기본값(ddof=0)을 사용하세요.
# 4. 최솟값과 최댓값을 구하세요.
# 5. 평균, 표준편차, 최솟값과 최댓값을 아래처럼 출력하세요.
#    다른 값에 비해 최솟값이 유난히 작은 이유를 생각해 보세요.
#
# 예상 결과
# 4212.6
# 1144.9
# 58.0 4987.0

file_path = "data/10_mct_tool.csv"

f_rot = np.loadtxt(file_path, delimiter=",", skiprows=1, usecols=4, encoding="utf-8")
print(f_rot.mean())
print(f_rot.std())
print(f_rot.min(), f_rot.max())


#! 10_02 실습 8. 걸러낸 값들만 모아 통계 내기
#
# 1. file_path가 가리키는 CSV에서 첫 줄의 열 이름을 건너뛰고 토크 열만 불러오세요.
# 2. 토크가 10을 초과하는 값만 골라내세요.
# 3. 선택한 값을 원래 순서대로 출력하세요.
# 4. 선택한 값의 개수와 평균을 한 줄에 출력하세요.
# 5. 전체 토크의 평균도 출력하고 선택한 값의 평균과 얼마나 차이 나는지 확인하세요.
#
# 예상 결과
# [ 21. 147. 146.  21.]
# 4 83.8
# 10.7
#
# 평균 차이는 반올림 전의 값으로 비교하고, 평균은 출력할 때 소수 첫째 자리까지 표시하세요.

file_path = "data/10_mct_tool.csv"
f_torque = np.loadtxt(file_path, delimiter=",", skiprows=1, usecols=5, encoding="utf-8")
cond = f_torque[f_torque > 10]
print(cond)
print(cond.size, np.round(cond.mean(), 1))
print(np.round(f_torque.mean(), 1))


#! 10_02 실습 9. 불러오기부터 통계까지 한 흐름으로
#
# 1. file_path가 가리키는 CSV에서 첫 줄의 열 이름을 건너뛰고 회전수와 토크 두 열을 함께 불러오세요.
# 2. 불러온 배열의 형태와 자료형을 한 줄에 출력하세요.
# 3. 회전수 열만 따로 꺼내세요.
# 4. 회전수가 2000 미만인 시점의 회전수만 골라내세요.
# 5. 선택한 시점의 개수와 평균 회전수를 한 줄에 출력하고, 다음 줄에 전체 평균을 출력하세요.
#    두 평균은 소수 첫째 자리까지 표시하세요.
#
# 예상 결과
# (40, 2) float64
# 4 933.0
# 4212.6

file_path = "data/10_mct_tool.csv"
rq = np.loadtxt(file_path, delimiter=",", skiprows=1, usecols=(4, 5), encoding="utf-8")
print(rq.shape, rq.dtype)
rot = rq[:, 0]
# print(rot)
cond = rot[rot < 2000]
print(cond.size, np.round(cond.mean(), 1))
print(np.round(rot.mean(), 1))


# ! 수업
# ? 중앙값은 절대오차를 최소화하는 값


def read_data(path):
    return np.loadtxt(path, delimiter=",", skiprows=1, encoding="utf-8", dtype=str)


def get_col_stats(data, col_idx):
    selected_col = data[:, col_idx].astype(int)
    avg = selected_col.mean()
    median = np.median(selected_col)
    std = selected_col.std()
    return round(avg, 2), round(median, 2), round(std, 2)


def check_low_rpm(data):
    rpm = data[:, 3].astype(int)
    low_rpms = rpm < 2000
    return data[:, 0][low_rpms], rpm[low_rpms]


def get_rpm_variation(data):
    rpm = data[:, 3].astype(int)
    rpm_goal = data[:, 5].astype(int)
    return rpm_goal - rpm


def print_data_summary(data, name):
    avg, median, std = get_col_stats(data, 3)
    low_time, low_rpm = check_low_rpm(data)
    print(f"""{name}
평균: {avg}, 중앙값: {median}, 표준편차: {std}
저속 경과초: {low_time}
저속 회전수: {low_rpm}
회전수 2000 미만 데이터 개수: {low_rpm.size}
""")


mct_a = read_data("data/10_mct_A.csv")
mct_b = read_data("data/10_mct_B.csv")

a_avg, a_median, a_std = get_col_stats(mct_a, 3)
b_avg, b_median, b_std = get_col_stats(mct_b, 3)

print_data_summary(name="mct_a", data=mct_a)
print_data_summary(name="mct_b", data=mct_b)


# 회전수와 목표회전수 차이
a_variation = get_rpm_variation(mct_a)
print(f"""[mct_a] 
회전수와 목표회전수 차이: {a_variation}
평균: {round(a_variation.mean(),2)}
중앙값: {np.median(a_variation)}
표준편차: {round(a_variation.std(),2)}
""")

b_variation = get_rpm_variation(mct_b)
print(f"""[mct_b] 
회전수와 목표회전수 차이: {b_variation}
평균: {round(b_variation.mean(),2)}
중앙값: {np.median(b_variation)}
표준편차: {round(b_variation.std(),2)}
""")
