readings = [
    ("PRESS-01", -0.1764),
    ("PRESS-02", 0.1000),
    ("PRESS-03", 0.0103),
    ("PRESS-04", -0.0126),
    ("PRESS-05", 0.2451),
    ("PRESS-06", 0.2131),
    ("PRESS-07", -0.0220),
    ("PRESS-08", -0.0366),
    ("PRESS-09", 0.0883),
    ("PRESS-10", -0.5406),
    ("PRESS-11", -0.1504),
    ("PRESS-12", -0.0071),
]
current_limit = 0.20
new_limit = 0.15

# 실제 이상 설비 ID입니다. 나머지 설비는 정상입니다.
faults = {"PRESS-10", "PRESS-11", "PRESS-12"}

# ── 06_02 풀이 ────────────────────────────────────────────
# 주어진 변수를 사용하세요. 각 목록 안에서 설비 ID의 순서는 자유입니다.

check_dict = {}
current_check = set()
new_check = set()
for press, value in readings:
    if value > current_limit or value < -current_limit:
        current_check.add(press)

    if value > new_limit or value < -new_limit:
        new_check.add(press)

check_dict[current_limit] = current_check
check_dict[new_limit] = new_check

# print(check_dict)

current_find = check_dict[current_limit] & faults
new_find = check_dict[new_limit] & faults
current_miss = faults - check_dict[current_limit]
new_miss = faults - check_dict[new_limit]

additional_check = new_check - current_check
additional_fault = additional_check & faults
additional_normal = additional_check - faults

output_log = f"""{current_limit:.2f} 기준  점검 {len(current_check)}대 / 발견 {len(current_find)}대 / 놓친 설비 {sorted(current_miss)}
{new_limit:.2f} 기준  점검 {len(new_check)}대 / 발견 {len(new_find)}대 / 놓친 설비 {sorted(new_miss)}
추가 점검  이상 {sorted(additional_fault)} / 정상 {sorted(additional_normal)}
"""

print(output_log)
