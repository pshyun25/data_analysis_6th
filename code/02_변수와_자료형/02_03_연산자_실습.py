# ! 수업
print(7//2) # 3(몫)
print(7%2) # 1(나머지)

print(2+3*4) # 14
print((2+3)*4) # 20

print(2**3) # 2의 3제곱

print("하"*3) # 하하하
print("-"*10)

# 시간 변환
print(1230//60) # 20분
print(1230%60) # 30초

# 온도 데이터 평균내서 저장 
# 64 83 71 77 69
temp_avg=(64+83+71+77+69)/5
print(temp_avg)
abnormal_temp=100
print(abnormal_temp-temp_avg)

# 비교연산자
print(5==5)
print(5!=5)
print(5>5)
print(5>=5)


# ! 실습
# 실습1
print("====1번====")
a=17
b=5
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a//b)
print(a%b)
print(a**b)

# 실습2
print("====2번====")
score1, score2, score3 = 40, 56, 97
avg=(score1+score2+score3)/3
print("평균:", avg)

square_width = 7
print("정사각형 넓이:", square_width**2)

width, length, height=3,4,5
print("직육면체 부피:", width*length*height)

# 실습3
print("====3번====")
print(50.0==50)
print(50.0!=50)
print(50>49.9999)
print(50<49.9999)
print(50>=49.9999)
print(50<=49.9999)

# 실습4
print("====4번====")
temp=85
is_temp_ok = 60 <= temp <= 90

pres=5
is_pres_ok = 3 <= pres <= 7

print("온도정상",is_temp_ok)
print("압력정상",is_pres_ok)
print("모두정상",is_temp_ok and is_pres_ok)

# 실습5
print("====5번====")
stock=100
print(stock)
stock += 50
print(stock)
stock -= 30
print(stock)
stock += 5
print(stock)

# 실습6
print("====6번====")
total_product, bad_product = 500, 23
print("불량률", bad_product/total_product*100, "%")

operation_time, total_time = 21, 24
print("가동률", operation_time/total_time*100, "%")

# 실습7
print("====7번====")
operation_minutes=500 
hours=operation_minutes//60
minutes=operation_minutes%60
print(hours,"시간",minutes,"분")
