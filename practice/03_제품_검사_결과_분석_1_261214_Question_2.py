# ? 종합 실습  |  문제 3. 제품 검사 결과 분석

# * 제품을 검사한 순서대로 결과를 기록했습니다. P와 p는 합격, F와 f는 불합격입니다.
# * 기록 양쪽의 공백은 검사 결과에 포함하지 않습니다. 검사 수량은 매번 달라질 수 있습니다.

# * 아래 기준을 적용하여 제품 검사 결과를 출력하세요.

# * [판정 및 표시 기준]
# * • 전체 제품 중 불합격한 비율이 30% 이상이거나 불합격이 2회 이상 연속으로
# *   발생하면 추가 검사가 필요합니다.
# * • 불합격률은 소수점 첫째 자리까지 표시합니다.
# * • 첫 번째 제품의 순번은 1입니다. 모든 제품이 합격했다면 최초 불합격 제품
# *   순번은 0으로 표시합니다.

"""
[출력 예시]
[제품 검사 결과]
전체 검사 수량: 10개
합격 수량: 8개
불합격 수량: 2개
불합격률: 20.0%
최초 불합격 제품 순번: 3
연속 불합격 발생 여부: True
추가 검사 필요 여부: True
"""

# 주어진 데이터
result = "  pPFFpPppPp  "

# 아래에 풀이를 작성하고 "PFPFPPFPPP"와 "  pPPp  "로도 확인해 보세요.
result = result.strip().lower()
total_amount = len(result)
pass_amount = result.count("p")
fail_amount = result.count("f")
fail_rate = fail_amount / total_amount * 100
fist_fail_number = result.find("f") + 1
is_consecutive_failure = "ff" in result
is_test = (fail_rate >= 30) or (is_consecutive_failure == True)

print(f"""
[제품 검사 결과]
전체 검사 수량: {total_amount}개
합격 수량: {pass_amount}개
불합격 수량: {fail_amount}개
불합격률: {fail_rate:.1f}%
최초 불합격 제품 순번: {fist_fail_number}
연속 불합격 발생 여부: {is_consecutive_failure}
추가 검사 필요 여부: {is_test}
""")
