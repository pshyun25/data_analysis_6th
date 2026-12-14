# ! 실습
print("=====1번=====")
machine = "PUMP_A"
temp = "87도"
print(f"설비 {machine}, 온도 {temp}")

print("=====2번=====")
score1, score2, score3 = 34, 59, 98
print(f"평균 {(score1+score2+score3)/3:.2f}")

print("=====3번=====")
value = 87.456
print(f"{value} / {value:.2f}")

print("=====4번=====")
# ? 처음 생각(실패)
text = " 5 , sensor_2 , WARNING , 0.78912 "
text_list = text.strip().lower().split(",")
print(text_list)
print(f"[센서 {text_list[1]}] 상태 {text_list[2]}, 측정값 {text_list[3]}")

# ? 정답지
text_list = text.strip().split(",")
sensor = text_list[1].strip()
status = text_list[2].strip().lower()
value = float(text_list[3].strip())
print(f"[센서 {sensor}] 상태 {status}, 측정값 {value:.2f}")

# ? 수업 해설
text_list = text.strip().split(" , ")
print(text_list)
sensor_log = f"[센서 {text_list[1]}] 상태 {text_list[2].lower()}, 측정값 {float(text_list[3]):.2f}"
print(sensor_log)
