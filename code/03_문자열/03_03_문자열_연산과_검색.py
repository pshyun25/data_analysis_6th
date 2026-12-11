print("=====1번====")
number = "01012345678"
print(len(number))

print("=====2번====")
message = "설비 고장 발생"
print("'고장' 키워드 포함 여부:", "고장" in message)
print("'정상' 키워드 포함 여부:", "정상" in message)

print("=====3번====")
sensor = "sensor-01-temp"
print("'-'개수:", sensor.count("-"))

print("=====4번====")
text = "temp_2024"
print(text.find("_"), "/", text.find("$"))
print(text.find("-"))  # -1(없다는 의미)
print(text.index("_"))


print("=====5번====")
file = "sensor_log.csv"
print(file.startswith("sensor"), file.endswith(".csv"))

print("=====6번====")
status = "WARNING"
print("WARNING" == status, "warning" == status)
