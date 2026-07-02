"""기상청 기상자료개방포털 대용량 API 수집 스크립트 (확장용 스켈레톤).

API 키 발급: https://data.kma.go.kr → 마이페이지 → API 키
사용: python collect_kma.py --dataset 특보이력 --from 2020 --to 2025
"""
import argparse
import json
import os
from pathlib import Path

import requests

BASE = "https://apihub.kma.go.kr/api/typ01/url"  # 데이터셋별 엔드포인트는 포털 문서 참고

DATASETS = {
    # dataset 이름: (엔드포인트, 기본 파라미터) — 필요 시 추가
    "특보이력": ("wrn_met_data.php", {"wrn": "W"}),
}


def collect(dataset: str, year_from: int, year_to: int, out_dir: Path):
    key = os.environ.get("KMA_API_KEY")
    if not key:
        raise SystemExit("환경변수 KMA_API_KEY를 설정하세요 (data.kma.go.kr에서 발급)")
    endpoint, params = DATASETS[dataset]
    out_dir.mkdir(parents=True, exist_ok=True)

    for year in range(year_from, year_to + 1):
        p = dict(params, tm1=f"{year}0101", tm2=f"{year}1231", authKey=key, help=0)
        r = requests.get(f"{BASE}/{endpoint}", params=p, timeout=30)
        r.raise_for_status()
        out = out_dir / f"{dataset}_{year}.txt"
        out.write_text(r.text, encoding="utf-8")
        print(f"저장: {out} ({len(r.text):,} bytes)")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset", choices=DATASETS, required=True)
    ap.add_argument("--from", dest="year_from", type=int, default=2020)
    ap.add_argument("--to", dest="year_to", type=int, default=2025)
    ap.add_argument("--out", default="output")
    a = ap.parse_args()
    collect(a.dataset, a.year_from, a.year_to, Path(a.out))
