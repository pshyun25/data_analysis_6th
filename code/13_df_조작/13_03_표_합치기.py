import pandas as pd
import numpy as np
from viewdt import viewdt as vd

# ! 13_03 실습 1. 로그에 설비 정보 붙이기
#
# 목표
# 로그에 없던 라인·도입연도를 대장에서 가져와 옆에 붙이기
#
# 1. 주조 로그 파일과 설비 대장 파일을 각각 읽어 크기를 출력
# 2. 두 표의 칸 이름을 나란히 출력해 공통으로 있는 칸을 찾기
# 3. 그 칸을 기준으로 두 표를 합치고 크기를 출력
# 4. 합친 표의 앞 두 줄에서 라인 칸이 채워졌는지 눈으로 확인
#
# 예상 결과
# 로그 200줄 8칸 · 대장 5줄 5칸 · 합친 표는 185줄 12칸

log_path = "data/13_diecasting_shot.csv"
master_path = "data/13_diecasting_master.csv"

log = pd.read_csv(log_path)
master = pd.read_csv(master_path)

print(log.columns.tolist(), "\n", master.columns.tolist())  # 설비ID

merged = log.merge(master, on="설비ID")
print(merged.shape)  # (185, 12)


# ! 13_03 실습 2. 합친 뒤 행 수로 검산하기
#
# 목표
# 두 가지 how의 행 수를 비교하고 원인 설비를 찾아내기
#
# 1. 로그와 대장을 읽어 로그를 왼쪽 표로 두고 기본 방식으로 합친 뒤 줄 수를 적기
# 2. 왼쪽 표를 다 남기는 방식으로 다시 합쳐 줄 수를 적기
# 3. 두 결과의 줄 수 차이를 계산하고, 그만큼이 어디로 갔는지 말해 보기
# 4. 왼쪽을 다 남긴 표에서 라인 칸이 빈 줄만 골라 설비 이름(설비ID)과 줄 수를 확인
#
# 예상 결과
# 기본 185줄 · 왼쪽 전부 200줄 · 차이 15줄 · 빈 칸인 줄은 전부 DIE-C-01

m_inner = log.merge(master, on="설비ID")
m_left = log.merge(master, on="설비ID", how="left")
print(m_inner.shape, m_left.shape)  #  (185, 12),(200, 12)
print(len(m_left) - len(m_inner))  # 15

unmatched = m_left[m_left["라인"].isna()]
print(unmatched.shape)  # (15, 12)
print(unmatched["설비ID"].unique())  # ['DIE-C-01']


# ! 13_03 실습 3. 합쳐서 라인별로 보기
#
# 목표
# 라인 정보를 붙인 뒤 양품이 아닌 샷을 위험한 순서로 정리
#
# 1. 로그와 대장을 왼쪽 표가 다 남도록 합치기
# 2. 라인이 비어 있는 줄을 걸러내고 남은 줄 수를 확인
# 3. 남은 표에서 품질등급이 양품이 아닌 줄만 고르기
# 4. 비스킷두께가 큰 순서로 세워 샷·설비ID·라인·비스킷두께·품질등급만 상위 5줄 출력
#
# 예상 결과
# 라인이 붙은 줄 185 · 양품 아닌 줄 34 · 맨 위는 샷 198 · A라인 · 27.0 · 불량


# m_left = log.merge(master, on="설비ID", how="left")
# unmatched = m_left[m_left["라인"].isna()]

matched = m_left[~(m_left["라인"].isna())]
print(matched.shape)  # (185, 12)

matched_fault = matched[matched["품질등급"] != "양품"]
print(matched_fault.shape)  # (34, 12)
print(
    matched_fault.sort_values("비스킷두께", ascending=False)[
        ["샷", "설비ID", "라인", "비스킷두께", "품질등급"]
    ].head()
)
