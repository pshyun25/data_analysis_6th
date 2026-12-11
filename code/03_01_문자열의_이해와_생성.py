# ! 수업

# ? 삼중 따옴표 """는 줄바꿈
notice = """설비 점검 안내
1. 전원 확인
2. 센서 점검"""
print(notice)

message = "설비 점검 안내\n1.전원확인\n2. 센서 점검"
print(message)

tab_message = "설비 점검 안내\t1.전원확인\t2. 센서 점검"
print(tab_message)

# ? 목표: I'm "Toad"
# ? 안과 밖을 서로 다른 따옴표로. 문자로 사용할 수 없는 기호도 \을 통해 문자로 사용 가능
# sentenc="I'm "Toad""
# print(sentenc)

# sentenc='I'm "Toad"'
# print(sentenc)

sentenc = 'I\'m "Toad"'
print(sentenc)

a = "a\\b"  # a\b
print(a)


# ! 실습
# 1번
print("=====1번=====")
message = """가동 점검표
1. 온도 확인
2. 압력 확인"""
print(message)

print("=====1번-다른방법=====")
print("가동 점검표\n1.온도 확인\n2. 압력 확인")


# 2번
print("=====2번=====")
code = "PUMP_A"
status = "정상"
date = "2025-01-15"
message = code + "/" + status + "/" + date
print(message)

# 3번
print("=====3번=====")
operation_time = 1200
message = (
    "설비:"
    + code
    + "\n상태:"
    + status
    + "\n가동:"
    + str(operation_time)
    + "\n점검:"
    + date
)
print(message)
