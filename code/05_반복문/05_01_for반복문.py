# ! 수업
rand_nums = [1, 67, 7, 2, 4, 8, 15, 9, 2, 4]
enum = enumerate(rand_nums)
print(enum)
print(type(enum))

for i in enum:
    print(i)

for i, v in enum:
    print(i, v)


# ! 실습
print("=====1번=====")
N = int(input("정수 입력:"))
list = []
even_num = []
descend_num = []

for i in range(1, N + 1):
    list.append(i)
    if i % 2 == 0:  # 또는 for문 밖에서 for i in range(2,N+1,2)하기
        even_num.append(i)

print(f"출력: {list}")
print(f"짝수: {even_num}")

for i in range(N, 0, -1):
    descend_num.append(i)
print(f"감소: {descend_num}")


print("=====2번=====")
N = int(input("정수 입력:"))
sum = 0
for i in range(1, N + 1):
    sum += i
print(f"합: {sum}")


print("=====3번=====")
for dan in range(2, 10):
    print(f"====={dan}단=====")
    for i in range(1, 10):
        print(f"{dan} X {i} = {dan*i} ")
    print("=" * 7)


print("=====4번=====")
N = int(input("측정 횟수:"))
count = 0
for i in range(N):
    num = int(input(f"{i+1}번째 값 입력:"))
    if num > 80:
        count += 1
print(f"초과 개수: {count}")
