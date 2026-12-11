# ! 수업
text = "PYTHON"
text_ko = "프로그래밍 언어 파이썬"

# * 시작 인덱스(0)를 생략하면 처음부터
print(text[:2])  # PY

# * 끝 인덱스를 생략하면 마지막(-1)까지
print(text[3:])  # HON

# * 음수 인덱스로 인덱싱 (방향성이 아니라 시작 지점을 결정함)
print(text[-3:])  # HON # 뒤에서 세 번째부터 마지막까지
print(text_ko[-3:])  # 파이썬
print(text_ko[:-5])  # 프로그래밍 언


# * 슬라이싱 중 스텝
print(text[::2])  # PTO
# # 첫 번째 :은 0부터 슬라이싱함을 의미, 두 번째 :2는 두 칸씩 건너뛰며 자름을 의미
print(text[1::2])  # YHN

# * step
print(text_ko[0:3:1])  # 프로그
# 첫 번째 0:3은 0부터 2까지의 글자, 두 번째 :1은 1칸씩 스텝
print(text_ko[::3])  # 프래언파
print(text_ko[::-1])  #! 문자열 뒤집기 공식
# 썬이파 어언 밍래그로프

# ! 실습
print("=====1번=====")
word = "SIGNAL"
print(word[0], "/", word[2], "/", word[5])

print("=====2번=====")
print(word[-1], "/", word[-2])

print("=====3번=====")
print(word[:3], "/", word[2:5])

print("=====4번=====")
text = "temp_sensor"
print(text[:4])

print("=====5번=====")
print(text[5:])

print("=====6번=====")
text = "sensor_01"
print(text[-2:])

print("=====7번=====")
print(word[::2])

print("=====8번=====")
print(word[::-1])
