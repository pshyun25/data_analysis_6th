# ! 수업
# ? 딕셔너리 키:값 / 값에는 셋, 리스트, 또 다른 딕셔너리 가능
sensor = {"모터온도": 78, "진동": 0.5, "위치": (2, 3), "데이터": [1, 2, 3, 4, 5, 6]}
# ? 키로 값을 꺼냄
print(sensor["모터온도"])

# ! 실습
print("==============1번==============")
sensor = {"설비 온도": 78, "진동": 0.5}
sensor["설비 온도"] = 90
sensor["모터 온도"] = 55
print(sensor)
print(sensor.get("데이터", 0))
print("설비 온도" in sensor)

print("==============2번==============")
sensor = {"설비 온도": 78, "진동": 0.5}
new_data = {"모터 온도": 90, "진동": 2.0}
sensor.update(new_data)
print(sensor)
del sensor["진동"]
print("센서 수:", len(sensor))

print("==============3번==============")
sensor = {"설비 온도": 78, "진동": 0.5, "모터 온도": 90}
avg = sum(sensor.values()) / len(sensor)
print(f"평균: {avg:.1f}")

max_value, max_key = 0, ""
for key, value in sensor.items():
    if value > max_value:
        max_value = value
        max_key = key
print("최댓값 센서:", max_key, max_value)


print("==============4번==============")
name = ["설비 온도", "진동"]
value = [78, 0.5]
sensor = dict(zip(name, value))
print(sensor)
for key, value in sensor.items():
    print(key, value)

print("==============5번==============")
sensor = {"설비 온도": 78, "진동": 0.5}
limit = {"설비 온도": 70, "진동": 1.0}
danger = []
for key, value in sensor.items():
    if value > limit[key]:
        danger.append(key)
print("경고 센서:", danger)

print("==============6번==============")
plant = {
    "1번 설비": {"온도": 78, "상태": "정상"},
    "2번 설비": {"온도": 83, "상태": "경고"},
}
print(plant["1번 설비"]["상태"])

for name, value in plant.items():
    if value["상태"] == "경고":
        print(name, "점검 필요")

print("==============7번==============")
row = ["온도,78", "압력,95", "진동,65"]
row_key = []
row_value = []

for i in row:
    text = i.split(",")
    print(text)
    row_key.append(text[0])
    row_value.append(float(text[1]))

print(dict(zip(row_key, row_value)))


print("==============8번==============")
sensor = {"설비 온도": 78, "진동": 0.5, "모터 온도": 55}
limit = {"설비 온도": 70, "진동": 1.0, "모터 온도": 50}
avg = sum(sensor.values()) / len(sensor)
print("평균:", avg)

danger = set()
for name, value in sensor.items():
    if value > limit[name]:
        danger.add(name)
print("위험 센서:", danger)
