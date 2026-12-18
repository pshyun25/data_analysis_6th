# ! 실습
# ? 1번
def print_check(name):
    print(f"{name} 점검 시작")


print_check("압축기A")
print_check("펌프1")


# ? 2번
def print_check_2(name, temp):
    print(name, temp, "도")


print_check_2("모터", 78)
print_check_2("펌프", 92)

# ? 3번
print_check_2(name="모터", temp=78)
print_check_2("모터", temp=78)  # 섞어 쓸 경우, 위치 인자가 키워드 인자보다 먼저 와야함
# print_check_2(name="모터", 78) 에러남


# ? 4번
def average(a, b):
    return (a + b) / 2


print("평균:", average(85, 90))


def calc_avg(num_list):
    list_len = len(num_list)
    if list_len != 0:
        return sum(num_list) / list_len
    else:
        print("비어있는 리스트입니다.")


list_avg = calc_avg([1, 2, 3, 45, 63, 95, 87, 26, 57])
print(list_avg)
list_avg = calc_avg([])
print(list_avg)


# ? 5번
def calc(values):
    avg = sum(values) / len(values)
    return min(values), max(values), avg


low, high, average = calc([75.3, 88.0, 49.1])
print(low, high, average)


# ? 5번 다른 방법
def calc(sensor_value_list):
    min = sensor_value_list[0]
    max = sensor_value_list[0]

    if len(sensor_value_list) == 0:  # 또는 if not sensor_value_list 로 작성해도 됨
        print("리스트가 비어있습니다.")
        return

    for i in sensor_value_list:
        if i < min:
            min = i
        if i > max:
            max = i

    return min, max, calc_avg(sensor_value_list)


low, high, average = calc([75.3, 88.0, 49.1])
print(low, high, average)
