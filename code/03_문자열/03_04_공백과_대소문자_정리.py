# ! 수업
# 문자열 공백 처리
status = "    정 상    "
print(status.strip())
print(status.lstrip())
print(status.rstrip())

status_2 = "===정=상======"
print(status_2.strip("="))
print(status_2.lstrip("="))
print(status_2.rstrip("="))

# 메서드 체이닝(공백 제거하고 대문자를 소문자로 변경)
status = "   NorMal     "
stripped_status = status.strip()
lowered_status = stripped_status.lower()
print(lowered_status)

trimmed_status = status.strip().lower()
print("체이닝 미적용:", status)
print("체이닝 적용:", trimmed_status)

# ! 실습
print("=====1번=====")
text = "ready"
print(text.upper())

print("=====2번=====")
text = "WARNING"
print(text.lower())

print("=====3번=====")
text = "kim chul soo"
print(text.title())

print("=====4번=====")
text1, text2 = "Fault", "FAULT"
print(text1 == text2)
print(text1.lower() == text2.lower())

print("=====5번=====")
text1, text2, text3 = "ABC", "abc", "Abc"
print("ABC:", text1.isupper(), text1.islower())
print("abc:", text2.isupper(), text2.islower())
print("Abc:", text3.isupper(), text3.islower())

print("=====6번=====")
message = "Sensor_LOG.CSV"
low_message = message.lower()
print("sensor로 시작 여부:", low_message.startswith("sensor"))
print(".csv로 종료 여부:", low_message.endswith(".csv"))

print("=====7번=====")
text = "  가동중  "
stripped_text = text.strip()
print(stripped_text)
print("[", stripped_text, "]")

print("=====8번=====")
text = "  대기  "
print("[" + text.lstrip() + "]", "[" + text.rstrip() + "]")

print("=====9번=====")
text = "***경고***"
print(text.strip("*"))

print("=====10번=====")
text = "  WARNING  "
print(text.strip().lower())

print("=====11번=====")
text = "  경보  "
print("[" + text + "]")
stripped_text = text.strip()
print("[" + stripped_text + "]")
