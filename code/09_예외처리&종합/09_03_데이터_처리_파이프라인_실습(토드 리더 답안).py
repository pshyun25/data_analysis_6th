# ? 1. 파일 행 수 확인하기
# data/09_ict_inspection_dirty.csv
import csv


def read_csv(file_path):
    try:
        with open(file_path, "r", encoding="UTF-8") as f:
            rows = list(csv.reader(f))
            return rows[0], rows[1:]
    except FileNotFoundError:
        print("파일 없음", file_path)
        return [], []


header, rows = read_csv("data/09_ict_inspection_dirty.csv")
print(f"열 {len(header)}개, 데이터 {len(rows)}행")


# ? 2. 부품 별로 검사 기록 분류하기


def group_by_part(data):
    part = {}
    miss = 0
    for row in data:
        row_name = row[1]
        if row_name == "":
            miss += 1
            continue

        # if row_name not in part:
        #     part[row_name] = []
        # part[row_name].append(row)
        part.setdefault(row_name, []).append(row)
    return part, miss


parts, miss = group_by_part(rows)
print(f"부품 {len(parts)}종, 부품명 누락 {miss}건")

# ? 3. 측정값 통계 구하기


def calc_stats(data, idx):
    values = []
    for row in data:
        try:
            values.append(float(row[idx]))
        except (IndexError, ValueError):
            continue

    if not values:
        return None

    len_valnes = len(values)

    return {
        "count": len_valnes,
        "average": round(sum(values) / len_valnes, 2),
        "max": max(values),
        "min": min(values),
    }


data_stats = calc_stats(rows, 2)
print(f"""개수 {data_stats['count']}건, 평균 {data_stats["average"]}
최대 {data_stats["max"]}, 최소 {data_stats["min"]}""")

# ? 4. 유효한 측정값과 제외 사유 구분하기


def verify_value(value, low=0, high=5000):
    if not value.strip():
        raise ValueError("빈칸")

    try:
        float_v = float(value)
    except ValueError:
        raise ValueError("숫자 변환 실패")

    if not (low <= float_v <= high):
        raise ValueError("범위 밖")
    return float_v


def verify_rows(data, idx, low=0, high=5000):
    valid_rows = []
    invalid_rows = []
    for i, row in enumerate(data):
        try:
            verify_value(row[idx], low=0, high=5000)
            valid_rows.append(row)
        except IndexError:
            invalid_rows.append((i, "열 없음"))
        except ValueError as e:
            invalid_rows.append((i, e))

    return valid_rows, invalid_rows


valid_rows, invalid_row_info = verify_rows(rows, 2)


# ? 5. 리포트 작성하기
def save_report(path, row_data, stats, valid, invalid):

    contents = f"""=== ICT 검사 분석 리포트 ===
전체 {len(row_data)}행, 유효 {len(valid)}건, 제외 {len(invalid)}건
측정값 통계
평균 {stats["average"]}
최대 {stats["max"]}
최소 {stats["min"]}
"""
    with open(path, "w", encoding="UTF-8") as f:
        f.write(contents)


save_report(
    path="data/09_report.txt",
    row_data=rows,
    stats=data_stats,
    valid=valid_rows,
    invalid=invalid_row_info,
)

# ? 6. 검산하기
valid_parts, miss = group_by_part(valid_rows)
part_counts = {}
counts = 0
for part in sorted(valid_parts):
    n = len(valid_parts[part])
    part_counts[part] = n
    counts += n

before, after = [], []

for row in valid_rows:
    before.append(row[0])

for part in valid_parts.values():
    for row in part:
        after.append(row[0])

sorted(before) == sorted(after)

print(part_counts, f"합계 {counts}건 {sorted(before) == sorted(after)}")
