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

filename = input("파일명:")
filename = os.path.join("data", filename)

value_sum = 0
total_count = 0
sum_count = 0
num_list = []
excuse = {"빈칸": 0, "문자": 0, "칸 없음": 0}

try:
    with open(filename, "r", encoding="UTF-8") as f:
        rows = list(csv.reader(f))
        total_count = len(rows) - 1
except FileNotFoundError:
    print("파일 없음")


for row in rows[1:]:
    try:
        value = row[2]
        num_list.append(float(value))
        value_sum += float(value)
        sum_count += 1

    except ValueError:
        if value.strip() == "":
            excuse["빈칸"] += 1
        else:
            excuse["문자"] += 1
        continue

    except IndexError:
        excuse["칸 없음"] += 1
        continue


print(num_list)

print(
    f"전체 {total_count}건, 집계 {sum_count}건, 제외 {total_count-sum_count}건, 합계 {value_sum}"
)

print(excuse)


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
#             rows = list(csv.reader(f))
#             read_count += 1

#     except FileNotFoundError:
#         print("파일 없음:", filename)

# print("읽은 파일:", read_count)


# ? 09_02 실습 5. 측정 실패 표시가 평균에 미치는 영향
#! 파일명: 09_ict_inspection_dirty.csv
# 실습 3에서 숫자만 담은 num_list

filename = os.path.join("data", "09_ict_inspection_dirty.csv")

with open(filename, "r", encoding="UTF-8") as f:
    rows = list(csv.reader(f))
    total_count = len(rows) - 1

max = float(input("상한:"))
min = float(input("하한:"))
total_count = 0
error_count = 0
check_num_sum = 0

for row in rows[1:]:
    total_count += 1
    try:
        value = row[2]
        if not (min <= float(value) <= max):
            error_count += 1
            raise ValueError("상한과 하한 범위 밖")
        else:
            check_num_sum += float(value)

    except ValueError:
        error_count += 1
        continue

    except IndexError:
        error_count += 1
        continue

print(f"검증 전 {sum_count}건, 평균 {value_sum / sum_count:.2f}")
print(f"검증 후 {total_count-error_count}건, 평균 {check_num_sum / total_count:.2f}")
