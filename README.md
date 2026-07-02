# 🛰️ kma-data-collector

기상청 기상자료개방포털 API 기반 기상·기후 데이터 수집 파이프라인

weather-explorer-web에서 사용하는 데이터의 수집·정제·검증 도구 모음.
수집 과정을 코드로 공개하여 데이터 출처와 가공 과정을 증빙합니다.

## 구조

```
├── src/
│   ├── build_index.py       # 태풍 JSON 파일들 → index.json 생성·검증
│   └── collect_kma.py       # 기상청 API 수집 (특보 이력 등 확장용)
├── requirements.txt
└── output/                  # 수집 결과 (weather-explorer-web/data 로 복사)
```

## 사용법

```bash
pip install -r requirements.txt

# 태풍 데이터 인덱스 재생성 + 무결성 검증
python src/build_index.py --dir ../weather-explorer-web/data/typhoon

# 기상청 API 수집 (API 키 필요: data.kma.go.kr 발급)
set KMA_API_KEY=발급받은키
python src/collect_kma.py --dataset 특보이력 --from 2020 --to 2025
```

## 데이터 출처

- 기상청 국가태풍센터: 태풍 경로·중심기압·최대풍속 (2001~2025)
- 기상자료개방포털(data.kma.go.kr) 대용량 API 서비스

## 확장 예정

- [ ] 호우·폭염·한파 특보 이력 → 체감 환산기 실제 사례 연동
- [ ] 관측 강수량·기온 극값 → 통계 대시보드
