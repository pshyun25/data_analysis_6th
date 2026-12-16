# ! 실습
print("=====1번=====")
goal = 25
start = 0
while start != goal:
    start = int(input("정답을 입력하세요:"))
print("정답입니다!")

print("=====2번=====")
is_found = False
count = int(input("횟수:"))
for i in range(count):
    num = int(input("값을 입력하세요:"))
    if num > 80:
        is_found = True
        break
if is_found:
    print("발견")
else:
    print("없음")
