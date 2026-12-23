# ? 09_02 실습 1. 오류가 나도 파일이 닫힐까?
#
# 검사 파일의 첫 줄을 읽다가 오류가 나면 파일이 닫히는지 확인합니다.
# 이 실습은 별도 파일에서 실행하세요.
#
# 1. data/09_ict_inspection.csv를 UTF-8로 열고 파일 객체를 f에 저장하세요.
# 2. 정수 하나를 입력받아 첫 줄에서 해당 인덱스의 글자를 출력하세요.
# 3. finally에서 파일을 닫고 f.closed를 출력해 닫혔는지 확인하세요.
# 4. 인덱스 0과 999를 각각 입력해 두 번 실행하세요.
# 5. IndexError는 처리하지 말고, 두 실행에서 파일이 닫혔는지 비교하세요.
#
# 확인할 결과
# 0을 입력하면 첫 글자 "검"과 "파일 닫힘: True"가 나옵니다.
# 999를 입력하면 "파일 닫힘: True"와 IndexError가 모두 보입니다.


# with open("data/09_ict_inspection.csv", "r", encoding="UTF-8") as f:
#     first_line = f.readline()
#     try:
#         num = int(input("정수 입력:"))
#         print(first_line[num])
#     finally:
#         f.close()
#         print("파일 닫힘:", f.closed)


# ? 09_02 실습 2. 검사 파일의 측정값 합계 구하기
#
# 파일이 없거나 일부 측정값을 읽을 수 없는 날에도 합계를 표시합니다.
#
# 1. 파일명만 입력받아 data 폴더에서 해당 CSV를 읽으세요.
# 2. 첫 줄은 헤더입니다. 둘째 줄부터 세 번째 칸인 측정값을 합산하세요.
# 3. 측정값 칸이 없거나 실수로 바꿀 수 없으면 그 행만 빼세요. 음수는 포함하세요.
# 4. 파일이 없으면 "파일 없음"을 출력하고 합계는 0.00으로 표시하세요.
# 5. 아래 두 파일명으로 각각 실행하고 합계를 소수 둘째 자리까지 출력하세요.
#
# 실행 예시 2회
#! 파일명: 09_ict_inspection_dirty.csv
# 합계: 27594.74
#
# 파일명: 09_없는파일.csv
# 파일 없음
# 합계: 0.00

import csv
import os

# filename = input("파일명:")
# filename = os.path.join("data", filename)

# value_sum = 0

# try:
#     with open(filename, "r", encoding="UTF-8") as f:
#         rows = list(csv.reader(f))
#         for row in rows[1:]:
#             try:
#                 value_sum += float(row[2])
#             except ValueError:
#                 continue
# except FileNotFoundError:
#     print("파일 없음")

# print(f"합계: {value_sum:.2f}")


# ? 다른 풀이

# try:
#     with open(filename, "r", encoding="UTF-8") as f:
#         rows = list(csv.reader(f))
# except FileNotFoundError:
#     print("파일 없음")


# for row in rows[1:]:
#     try:
#         value_sum += float(row[2])
#     except ValueError:
#         print("이상값 발견:", row[2])
#         continue
#     except TypeError:
#         print("이상값 발견:", row[2])
#         continue

# print(f"합계: {value_sum:.2f}")


# ? 09_02 실습 3. 합계에서 빠진 검사 기록 확인하기
#! 파일명: 09_ict_inspection_dirty.csv

# filename = input("파일명:")
# filename = os.path.join("data", filename)

# value_sum = 0
# total_count = 0
# count = 0
# num_list = []
# errors = {"빈칸": 0, "문자": 0, "칸 없음": 0}

# try:
#     with open(filename, "r", encoding="UTF-8") as f:
#         rows = list(csv.reader(f))[1:]
#         total_count = len(rows)
# except FileNotFoundError:
#     print("파일 없음")


# for row in rows:
#     try:
#         value = row[2]
#         num_list.append(float(value))
#         value_sum += float(value)
#         count += 1

#     except ValueError:
#         if value.strip() == "":  # * 또는 if str(e).endswith("''") :
#             errors["빈칸"] += 1
#         else:
#             errors["문자"] += 1
#         continue

#     except IndexError:
#         errors["칸 없음"] += 1
#         continue


# print(num_list)

# print(
#     f"전체 {total_count}건, 집계 {count}건, 제외 {total_count-count}건, 합계 {value_sum:.2f}"
# )

# print(errors)


# ? 09_02 실습 4. 검사 파일 하나가 빠져도 계속 읽기

# filename_list = [
#     "09_ict_inspection.csv",
#     "09_없는파일.csv",
#     "09_ict_inspection_dirty.csv",
# ]

# read_count = 0

# for filename in filename_list:
#     path = os.path.join("data", filename)

#     try:
#         with open(path, "r", encoding="UTF-8") as f:
#             f.read()
#             read_count += 1

#     except FileNotFoundError:
#         print("파일 없음:", filename)
#         continue

# print(f"읽은 파일: {read_count}개")


# ? 09_02 실습 5. 측정 실패 표시가 평균에 미치는 영향

filename = os.path.join("data", "09_ict_inspection_dirty.csv")

# 검증 전
value_sum = 0  # 모든 값 총합
count = 0  # 숫자 기준에 맞는 경우 수
# 검증 후
check_value_sum = 0  # 검증 기준을 만족하는 모든 값 총함
check_error_count = 0  # 검증 기준에 맞지 않는 경우 수

max = float(input("상한:"))
min = float(input("하한:"))

with open(filename, "r", encoding="UTF-8") as f:
    rows = list(csv.reader(f))[1:]
    total_count = len(rows)

for row in rows:
    try:
        value = row[2]
        value_sum += float(value)
        count += 1
        if not (min <= float(value) <= max):
            raise ValueError("상한과 하한 범위 밖")
        else:
            check_value_sum += float(value)

    except ValueError:
        check_error_count += 1
        continue

    except IndexError:
        check_error_count += 1
        continue

check_count = check_count = total_count - check_error_count  # 검증 기준에 맞는 경우 수

print(f"검증 전 {count}건, 평균 {value_sum / count:.2f}")
print(f"검증 후 {check_count}건, 평균 {check_value_sum / check_count:.2f}")
