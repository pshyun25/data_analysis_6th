# ? 02_01~06_02 종합 실습  |  문제 2. 프레스 알림 기준 비교  ★★★★☆

# * 프레스 12대의 진동 기록에 기존 알림 기준(0.20)과 변경 기준(0.15)을 각각 적용하세요.
# * 기준을 낮추면 점검 대상이 얼마나 늘고, 실제 이상 설비를 몇 대 더 찾아내는지 비교합니다.

# * readings에는 설비마다 (설비 ID, Y축 진동값)이 한 쌍씩 들어 있습니다.
# * 진동값의 절댓값이 기준값을 초과하면 알림이 발생하고 해당 설비가 점검 대상이 됩니다.
# * 반올림 없이 비교하세요. 예를 들어 -0.20은 0.20 기준에서는 제외되고 0.15 기준에서는 포함됩니다.
# * 기준값을 키로, 점검 대상 ID의 셋을 값으로 하는 딕셔너리를 만드세요.

# * faults는 전체 설비를 점검한 뒤 실제로 이상이 확인된 설비의 ID를 모은 셋입니다.
# * 먼저 진동값만으로 두 기준의 점검 대상을 정한 뒤, faults와 비교하세요.

# * 아래 예시처럼 세 줄만 출력하세요. 기준값은 소수점 둘째 자리까지 표시합니다.
# * 첫째 줄과 둘째 줄에는 0.20, 0.15 순으로 다음 세 항목을 출력하세요.
# *   점검       해당 기준에서 알림이 발생한 설비 대수
# *   발견       알림이 발생한 설비 중 실제로 이상이 있었던 설비 대수
# *   놓친 설비   실제로 이상이 있었지만 알림이 발생하지 않은 설비의 ID 목록
# * 셋째 줄에는 0.20에서는 제외되고 0.15에서만 점검 대상이 된 설비 ID를 이상과 정상으로 나눠 출력하세요.

"""
[주어진 데이터의 예상 출력]
0.20 기준  점검 3대 / 발견 1대 / 놓친 설비 ['PRESS-11', 'PRESS-12']
0.15 기준  점검 5대 / 발견 2대 / 놓친 설비 ['PRESS-12']
추가 점검  이상 ['PRESS-11'] / 정상 ['PRESS-01']
"""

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


def get_check_id(readings, limit):
    check_id = set()

    for reading in readings:
        id = reading[0]
        vib = float(reading[1])

        if vib > limit or vib < -limit:
            check_id.add(id)

    return check_id


current_check_id = get_check_id(readings, current_limit)
new_check_id = get_check_id(readings, new_limit)


def compare_faults(check_id, faults):
    find = check_id & faults
    miss = faults - check_id
    return find, miss


current_find, current_miss = compare_faults(current_check_id, faults)
new_find, new_miss = compare_faults(new_check_id, faults)


# 새 기준에서 추가된 점검 대상
additional_check = new_check_id - current_check_id

# 추가 점검 대상 중 이상 설비와 정상 설비
additional_fault = faults & additional_check
additional_normal = additional_check - faults


print(
    f"""{current_limit:.2f} 기준  점검 {len(current_check_id)}대 / 발견 {len(current_find)}대 / 놓친 설비 {sorted(current_miss)}
{new_limit:.2f} 기준  점검 {len(new_check_id)}대 / 발견 {len(new_find)}대 / 놓친 설비 {sorted(new_miss)}
추가 점검  이상 {sorted(additional_fault)} / 정상 {sorted(additional_normal)}"""
)
