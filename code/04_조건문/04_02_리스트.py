# ! 실습
print("====1번====")
temps = [25, 26, 24, 27, 26]
print(temps, len(temps))
empty = []
print(len(empty))

print("====2번====")
temps = [22, 24, 27, 29, 26, 23]
print(temps[0])
print(temps[2])
print(temps[-1])

print("====3번====")
output = [120, 95, 130, 110, 88, 102]
first = float(output[0])
last = float(output[-1])
print(first + last)
print((first + last) / 2)

print("====4번====")
temps = [22, 24, 27, 29, 26, 23, 25, 28, 30, 21]
print(temps[:3])
print(temps[-3:])
print(len(temps[:3]), len(temps[-3:]))

print("====5번====")
hours = [3, 4, 5, 6, 5, 4, 6, 7, 8, 7, 5, 3]
first = hours[:6]
second = hours[-6:]
print(len(hours[:6]), len(hours[-6:]))

# ? first에 second 붙이기
# ! extend 메서드는 결과를 반환하지 않기 때문에 NoneType (first 리스트 자체가 바로바로 바뀜)
print(first.extend(second))  # None
# print(len(first.extend(second))) # ! 따라서 길이를 셀 수 없으므로 에러 발생
result = first.extend(second)
print(result, type(result))  # None <class 'NoneTyle'>


print("====6번====")
temps = [25, 26, 240, 28, 27]
print(240 in temps)

temps[temps.index(240)] = 24  # ? 인덱스로 값 바꾸기
print(temps)
print(240 in temps)

print("====7번====")
temps = []
temps.append(30)
print(temps)
temps.insert(0, 28)
print(temps)
temps.extend([31, 32])
print(temps)

print("====8번====")
temps = [25, 26, 999, 24, 28, 26]
temps.remove(999)
print(temps)
x = temps.pop(1)
print(x)
del temps[0]
print(temps)

print("====9번====")
temps = [27, 24, 30, 22, 26, 24, 28]
temps.sort()
print(temps)
temps.reverse()
print(temps)
print(temps.count(24))
print(temps.index(24))
