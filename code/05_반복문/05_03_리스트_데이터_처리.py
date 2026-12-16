# ! 실습
print("=====1번=====")
temp = [25, 32, 28, 35, 19, 31, 27]
for i in temp:
    if i >= 30:
        print(f"고온: {i}")

print("=====2번=====")
time = [3, 8, 12, 6, 10, 4, 9]
for i in time:
    if 5 <= i <= 10:
        print(i)

print("=====3번=====")
temp = [32, 8, 12, 36, 10, 4, 39]
sum, count = 0, 0
for i in temp:
    if i > 30:
        sum += i
        count += 1
print(f"합: {sum} / 개수: {count} / 고온 평균: {sum/count:.2f}")

print("=====4번=====")
temp = [25, 32, 28, 35, 27, 31, 24, 33]
high_temp = []
for i in temp:
    if i > 30:
        high_temp.append(i)
print(f"{high_temp} / 개수: {len(high_temp)}")

print("=====5번=====")
c_temp = [25, 26, 24, 28, 27]
f_temp = []
for i in c_temp:
    f_value = i * 1.8 + 32
    f_temp.append(f_value)
print(f_temp)

print("=====6번=====")
temp = [25, 32, 28, 35, 27, 31, 24, 33, 29, 36]
sum = 0
high_temp = []
sum_high = 0
for i in temp:
    sum += i
    if i > 30:
        high_temp.append(i)
        sum_high += i
print(
    f"전체 평균: {sum/len(temp)} / 고온 개수: {len(high_temp)} / 고온 평균: {sum_high/len(high_temp)}"
)
