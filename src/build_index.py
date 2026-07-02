import argparse, json
from pathlib import Path
REQUIRED_POINT_KEYS = {"time", "lat", "lon"}
def validate(data, fname):
    errors = []
    for key in ("year", "seq", "name_ko", "name_en", "eff", "track"):
        if key not in data: errors.append(f"{fname}: '{key}' 누락")
    for i, p in enumerate(data.get("track", [])):
        missing = REQUIRED_POINT_KEYS - p.keys()
        if missing: errors.append(f"{fname}: track[{i}] {missing} 누락")
        if not (0 <= p.get("lat", -1) <= 60 and 100 <= p.get("lon", -1) <= 180):
            errors.append(f"{fname}: track[{i}] 좌표 범위 이상 ({p.get('lat')}, {p.get('lon')})")
    return errors
def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--dir", required=True)
    args = ap.parse_args(); d = Path(args.dir)
    entries, all_errors = [], []
    for f in sorted(d.glob("*.json")):
        if f.name == "index.json" or not f.stem[-4:].isdigit(): continue
        data = json.loads(f.read_text(encoding="utf-8"))
        if "track" not in data:
            print(f"건너뜀 (경로 데이터 아님): {f.name}"); continue
        all_errors += validate(data, f.name)
        entries.append({"file": f.name, "year": data["year"], "seq": data["seq"],
            "name_ko": data["name_ko"], "name_en": data["name_en"], "eff": data["eff"],
            "min_pressure_hpa": data.get("min_pressure_hpa"), "max_wind_ms": data.get("max_wind_ms"),
            "point_count": len(data["track"])})
    if all_errors:
        print("검증 실패:")
        for e in all_errors: print(" -", e)
        raise SystemExit(1)
    entries.sort(key=lambda x: (x["year"], x["seq"]))
    index = {"count": len(entries), "description": "2001-2025 우리나라 영향 태풍 경로 데이터",
             "eff_codes": {"상륙": 1, "직접영향": 2}, "typhoons": entries}
    out = d / "index.json"
    out.write_text(json.dumps(index, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"OK: {len(entries)}개 태풍 검증 완료 → {out}")
if __name__ == "__main__": main()
