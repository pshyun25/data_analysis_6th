# ! 수업
# ? replace("A","B") 문자열의 모든 A를 B로 교체
raw_status = "  정 상    가  동 "
print(raw_status.replace(" ", ""))

phone_number = "010-1234-5678"
print(phone_number.replace("-", ""))

text = " # 정 상#  가 ## 동  "
print(text.replace("#", "").replace(" ", ""))

# join() 메서드
fruit_basket = "사과, 배, 복숭아, 포도"
split_basket = fruit_basket.split(",")
joined_basket = ",".join(split_basket)
print("쪼개짐:", split_basket)
print("다시 붙임:", joined_basket)

# split+join은 replace와 같은 결과
# 리스트가 필요하면 split+join 사용, 리스트 안 만들어도 되면 replace 사용
print(fruit_basket.replace(", ", "/"))


# ! 실습
print("====1번====")
info = "설비 정상 가동"
print(info.replace("정상", "점검"))

print("====2번====")
text = "PUMP A 03"
print(text.split())

print("====3번====")
text = "a,b,c,d"
print(text.split(","))

print("====4번====")
text = "a,b,c,d"
print(text.split(",", 1))

print("====5번====")
date = "2025,01,15"
split_date = date.split(",")
joined_date = "-".join(split_date)
print(joined_date)

my_list = ["2025", "01", "15"]
print("-".join(my_list))

print("====6번====")
print("2025", "01", "15", sep="-")
print("2025", "01", "15", sep=",")

print("====7번====")
date = "2025/01/15"
split_date = date.split("/")
joined_date = "-".join(split_date)
print(joined_date)

print("-".join(date.split("/")))

print("====8번====")
csv = "1, NORMAL ,25.3"
split_csv = csv.split(",")
print(split_csv[1].replace(" ", "").lower())
