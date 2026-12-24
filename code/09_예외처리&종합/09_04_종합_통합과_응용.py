# ? 09_03에서 사용한 함수 가져옴
import csv


def read_csv(file_path):
    try:
        with open(file_path, "r", encoding="UTF-8") as f:
            rows = list(csv.reader(f))
            return rows[1:]
    except FileNotFoundError:
        print("파일 없음", file_path)  # 아무것도 return 안하면 자동으로 None이 반환됨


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


# ? 실습 1. 검사 파일을 요약하는 함수 만들기
def analyze(path, idx=2, low=0, high=5000):
    rows = read_csv(path)

    if rows == None:
        return None

    valid, invalid = verify_rows(data=rows, idx=idx, low=low, high=high)
    stats = calc_stats(data=valid, idx=idx)

    result = {"total": len(rows), "valid": len(valid)}
    if valid:
        result["mean"] = stats["average"]

    return result


analyze("data/09_ict_inspection_dirty.csv")

# ? 실습 2. 파일이 누락된 날의 분석 결과 확인하기
files = ["09_ict_inspection.csv", "09_없는파일.csv", "09_ict_inspection_dirty.csv"]

for file in files:
    result = analyze(file)
    if result == None:
        print("존재하지 않는 파일입니다.")
    else:
        print(file, result)

print(analyze(path="09_ict_inspection_dirty.csv", low=9000, high=9999))


# ? 실습 3. 측정값과 기준값의 유효 건수 비교하기
a = analyze(path="09_ict_inspection_dirty.csv")
b = analyze(path="09_ict_inspection_dirty.csv", idx=3, low=0, high=12000)

print("측정값", a)
print("측정값", b)
