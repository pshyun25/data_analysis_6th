# ! 실습
print("====1번====")
age = int(input("나이:"))
is_adult = age >= 19
if is_adult == True:
    print("성인입니다")
else:
    print("미성년자입니다")


print("====2번====")
temp = int(input("온도:"))
if temp > 80:
    print("위험")
elif temp > 60:
    print("주의")
else:
    print("정상")

print("====4번====")
id = "pshyun"
password = "0225"
in_id = input("아이디:")
in_password = input("비밀번호:")
if (id == in_id) and (password == in_password):
    print("로그인 성공")
else:
    print("로그인 실패")

print("====5번====")
temp = float(input("온도:"))
vib = float(input("진동:"))
current = float(input("전류:"))
if temp > 80 or vib > 4.0:
    print("위험: 즉시 정지")
elif current > 60 and temp > 70:
    print("주의: 부하 점검")
elif vib > 2.5:
    print("주의: 진동 관찰")
else:
    print("정상")

print("====6번====")
temp = float(input("온도:"))
if temp >= 90:
    print("위험")
elif temp >= 70:
    print("주의")
else:
    print("정상")

print("====7번====")
log = input("로그 상태:").strip().upper()
if log[:3] != "ST=":
    print("형식 오류")
else:
    log = log[3:].strip()
    if log == "NORMAL":
        print("정상")
    elif "WARN" in log:
        print("주의")
    elif log == " ":
        print("미입력")
    else:
        print("미등록")


if log.startswith("ST="):
    trimmed_log = log[3:].strip()
    if trimmed_log == "NORMAL":
        print("정상")
    elif trimmed_log == "WARN" or trimmed_log == "WARNING":
        print("주의")
    elif log == "":
        print("미입력")
    else:
        print("미등록")
else:
    print("형식 오류")

# ? match-case
# ? match에 적어둔 변수와 case에 적어둔 것과 "일치"하는지만 사용 가능(if문은 다른 표현도 가능)
status = "WARNING"
match status:
    case "NORMAL":
        print("정상")
    case "WARN" | "WARNING":
        print("주의")
    case _:
        print("미등록")

# ? 삼항 연산자와 if문 비교
temp = float(input("온도:"))
status = "위험" if temp > 80 else "정상"
print(status)

if temp > 80:
    status = "위험"
else:
    status = "정상"
