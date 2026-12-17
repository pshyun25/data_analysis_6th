# ! 수업
# ? 튜플 언패킹(튜플의 각 값을 여러 변수에 한번에 할당)
a, b, c = (1, 2, 3)
print(a)
print(b)
print(c)

# ? 튜플의 원본은 변하지 않는다
sensor = ("모터온도", 78)
# sensor[1] = 80 # 에러 발생

# ? 튜플 리스트
sensor = [
    ("모터온도", 78),
    ("배어링진동", 0.5),
    ("설비전류", 4.5),
    ("모터온도", 78),
    ("배어링진동", 0.5),
    ("설비전류", 4.5),
    ("모터온도", 78),
    ("배어링진동", 0.5),
    ("설비전류", 4.5),
]
print(len(sensor))

for name in sensor:
    print(name)

for name, value in sensor:
    if value > 75:
        print(name, "경고")

sensor = ("모터온도", 78, (3, 5))
print(sensor[2])  # (3,5)
print(sensor[2][0])  # 3
print(sensor[0][1])  # 터


# ! 셋 (중복 거르기) : {}, set()
# ? 합집합 : union() 또는 | / 교집합 : intersection() 또는 & / 차집합 : difference() 또는 -


# ! 실습
print("=====1번=====")
sensor = ("모터온도", 78)
print(sensor[0], sensor[1])
name = sensor[0]
value = sensor[1]
print(name)
print(value)

print("=====2번=====")
sensor = [
    ("모터온도", 95),
    ("배어링진동", 0.5),
    ("설비전류", 4.5),
]
for name, value in sensor:
    print(name, value)
    if value > 90:
        print(name, "경고")

print("=====3번=====")
sensor = [
    ("모터온도", 95, (1, 2)),
    ("배어링진동", 0.5, (3, 4)),
    ("설비전류", 4.5, (7, 6)),
]

target = "----x<=5 센서 목록----"

for name, value, loc in sensor:
    print(f"센서 이름: {name} / 위치: x좌표{loc[0]}, y좌표{loc[1]}")
    if loc[0] <= 5:
        target += "\n"
        target += name
print(target)

print("=====4번=====")
ids = ["S01", "S02", "S01", "S03", "S02"]  # ? 리스트를
unique = set(ids)  # ? 셋으로 바꾸면서 중복값이 사라짐
print(unique)
sort = sorted(unique)
print(sort, len(sort))

print("=====5번=====")
line_a = {"S01", "S02", "S03", "S05"}
line_b = {"S03", "S04", "S05"}
print(line_a | line_b)
print("공통:", line_a & line_b)
print("A만:", line_a - line_b)
print("B만:", line_b - line_a)

print("=====6번=====")
yesterday = {"S01", "S02", "S03"}
today = {"S02", "S03", "S05"}
print("신규 이상:", today - yesterday)
print("지속 이상:", today & yesterday)
