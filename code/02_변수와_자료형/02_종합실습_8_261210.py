# ? 1. 교통카드 잔액 갱신하기
# * 현재 잔액은 3,000원입니다.카드 번호와 충전할 금액을 input()으로 각각 입력받으세요.
# * 1. 잔액 변수에 충전 금액을 더하고, 카드 번호와 충전 직후 잔액을 출력하세요.
# * 2. 같은 잔액 변수에서 버스 요금 1,500원을 빼고, 결제 후 잔액을 출력하세요.

###출력 결과(예시)###
# 카드 번호: 0084
# 충전 후 잔액: 8000
# 사용 후 잔액: 6500

initial_money=3000
fee=1500

card_num=input("카드 번호:")
add=int(input("충전할 금액:"))
added_money=initial_money+add
print("충전 후 잔액:",added_money)
final_money=added_money-fee
print("사용 후 잔액:",final_money)


# ? 2. 두 영상의 재생 시간 합치기
# * 두 영상의 길이를 각각 초 단위의 정수로 입력받으세요.
# * 두 길이를 더한 뒤, 전체 재생 시간이 몇 분 몇 초인지 출력하세요.

###출력 결과(예시)###
# 영상 전체 길이: 2분 55초

length1=int(input("첫 번째 영상 길이(초):"))
length2=int(input("두 번째 영상 길이(초):"))
total_length=length1+length2
minutes=total_length//60
seconds=total_length%60
print("영상 전체 길이 ", minutes,"분 ", seconds,"초")


# ? 3. 평균 점수와 수료 여부 구하기
# * 필기 점수와 실습 점수를 각각 입력받으세요.
# * 두 점수에는 소수점이 있을 수 있습니다.
# * 1. 두 점수의 평균을 구해 출력하세요.
# * 2. 평균이 80점 이상이고 실습 점수가 70점 이상이면 수료입니다.
# * 3. 수료 여부를 True 또는 False로 출력하세요.

###출력 결과(예시)###
# 필기 점수: 97.5
# 실습 점수: 62.5
# 점수 평균: 80
# 수료 여부: False

score1=float(input("필기 점수:"))
score2=float(input("실습 점수:"))
avg=(score1+score2)/2
is_pass=(avg>=80) and (score2>=70)
print("점수 평균:", avg)
print("수료 여부:", is_pass)