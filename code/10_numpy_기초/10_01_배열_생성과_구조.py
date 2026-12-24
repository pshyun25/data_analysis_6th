import numpy as np

# print(np.__version__)

# ? 리스트 출력시에는 ,가 있는데
# print([1, 2, 3, 4])
# print(type([1, 2, 3, 4]))

# ? NumPy 배열을 출력 시에는 ,가 없고 아예 다른 타입임
# array = np.array([1, 2, 3, 4])
# print(array)
# print(type(array))

print("일차원\n", np.zeros(3))
print("이차원\n", np.zeros((3, 3)))

# ? 어레이에서 마지막에 , 붙이면 보기좋게 정리됨
[
    [1, 2, 3],
    [4, 5, 6],
]

# ? 실습 1번
celsius = np.array([30, 30, 30, 30, 29, 30])
print("섭씨:", celsius)
print("화씨:", celsius * 1.8 + 32)

# ? 실습 2번
print(np.linspace(0, 70, 8))

# ? 실습 3번
print(np.arange(0, 40, 5))

# ? 실습 4번
pairs = np.array(
    [
        [30, 15.44],
        [30, 18.69],
        [30, 62.48],
        [30, 18.37],
    ]
)
print(pairs.ndim)
print(pairs.shape)
print(pairs.size)

# ? 실습 5번
current = np.array([15.44, 18.69, 62.48, 18.37])
print(current.dtype)
print(current.astype(int))

# ? 실습 6번
cycle = np.array(
    [21156, 15611, 15633, 15601, 15607, 15557, 15557, 15636, 15600, 15634, 21207, 15554]
)
cycle = cycle.reshape(3, 4)
print(cycle)

# ? 실습 7번
readings = np.array(
    [
        30,
        15.44,
        4603,
        30,
        18.69,
        4603,
        30,
        62.48,
        4967,
        30,
        18.37,
        4603,
    ]
)
readings_2d = readings.reshape(-1, 3)
print(readings_2d)
print(readings_2d.flatten())
