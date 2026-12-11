# ! 수업
# temp=input("온도:")

int() # int는 소수점 있는 글자 25.5를 바로 못 바꿈
float()
str()
bool()

int_number=30
float_number=33.3

print("=====int -> float=====")
print(float(int_number))
print(type(float(int_number)))

print("=====int -> str=====")
print(str(int_number))
print(type(str(int_number))) 

str_int_number="40"
str_float_number="44.4"

print("=====str(int) -> int=====")
print(int(str_int_number))
print(type(int(str_int_number)))

print("=====str(float) -> int=====")
# print(int(str_float_number)) 
# ! 정수 형태와 완전히 같은 문자열만 변경 가능
# ! 실수 모양, 다른 일반 글자는 정수형으로 변경 불가

print("=====str(int) -> float=====")
print(float(str_int_number))
print(type(float(str_int_number)))


# age=int(input("나이를 입력해주세요:"))
# print("내년 나이: ", age+1, "살")

# age=25
# print("나이:", age)
# message="나이: " + str(age)
# print(message)

# ! 실습
name=input("이름:")
print("안녕하세요", name,"님!")

birth_year=int(input("태어난 년도:"))
this_year=2026
age=this_year-birth_year
print("나이:", age,"세")

nation=input("거주 국가:")
city=input("도시:")
message=nation+"의 "+city+"에서 거주하시는군요!"
print(message)

num1=int(input("첫 번째 숫자 입력:")) 
num2=int(input("두 번째 숫자 입력:")) 
sum=num1+num2
diff=abs(int(num1)-int(num2))
print("합:",sum, "차:", diff)

temp=float(input("온도를 입력하세요:"))
is_over_80=temp>80
print("온도가 80도보다 높다:", is_over_80)

score1=float(input("국어 성적 :"))
score2=float(input("수학 성적 :"))
score3=float(input("영어 성적 :"))
avg=(score1+score2+score3)/3
is_score_ok=avg>=60
print("평균은 60점 이상이다:",is_score_ok)