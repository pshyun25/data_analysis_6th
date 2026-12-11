# ! 수업
# ? replace("A","B") 문자열의 모든 A를 B로 교체
raw_status = "  정 상    가  동 "
print(raw_status.replace(" ", ""))

phone_number = "010-1234-5678"
print(phone_number.replace("-", ""))

text = " # 정 상#  가 ## 동  "
print(text.replace("#", "").replace(" ", ""))


# ! 실습
print("====1번====")
info = "설비 정상 가동"
print(info.replace("정상", "점검"))

print("====2번====")
text = "PUMP A 03"
print(text.split())

print("====3번====")
text = "a, b, c, d"
print(text.split(", "))
