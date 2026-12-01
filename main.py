#!/usr/bin/env python3
"""Daily summaries for local PM2.5 and PM10 sensor CSV exports."""
import argparse,csv,json,math,sys
from datetime import datetime
from pathlib import Path
from collections import defaultdict

def summarize(rows):
    days=defaultdict(lambda:{"pm25":[],"pm10":[]}); issues=[]
    for line,row in enumerate(rows,2):
        try:
            stamp=(row["timestamp"] or "").replace("Z","+00:00")
            day=datetime.fromisoformat(stamp).date().isoformat()
            p25=float(row["pm25"]); p10=float(row["pm10"])
            if not math.isfinite(p25) or not math.isfinite(p10) or p25<0 or p10<0: raise ValueError("readings must be finite and non-negative")
            days[day]["pm25"].append(p25); days[day]["pm10"].append(p10)
        except (KeyError,TypeError,ValueError) as exc: issues.append(f"row {line}: {exc}")
    result=[]
    for day,metrics in sorted(days.items()):
        item={"date":day}
        for key,values in metrics.items():
            item[key]={"count":len(values),"mean":round(sum(values)/len(values),4),"max":max(values)}
        result.append(item)
    return {"days":result,"valid_rows":sum(x["pm25"]["count"] for x in result),"issues":issues}

def self_test():
    rows=[{"timestamp":"2026-01-01T00:00:00Z","pm25":"10","pm10":"20"},{"timestamp":"2026-01-01T01:00:00Z","pm25":"20","pm10":"30"}]
    out=summarize(rows)
    assert out["days"][0]["pm25"]["mean"]==15
    print("AirQuality Log self-test: OK")

def main():
    ap=argparse.ArgumentParser(description="Summarize local PM sensor readings.")
    ap.add_argument("file",nargs="?",type=Path); ap.add_argument("--json",action="store_true"); ap.add_argument("--self-test",action="store_true")
    a=ap.parse_args()
    if a.self_test: self_test(); return 0
    if not a.file: ap.error("CSV file is required")
    try:
        with a.file.open(newline="",encoding="utf-8-sig") as f:
            reader=csv.DictReader(f)
            if not reader.fieldnames or not {"timestamp","pm25","pm10"}.issubset(reader.fieldnames): raise ValueError("CSV needs timestamp,pm25,pm10 columns")
            result=summarize(reader)
    except (OSError,UnicodeError,ValueError,csv.Error) as exc: print(exc,file=sys.stderr); return 2
    print(json.dumps(result,indent=2) if a.json else f"{len(result['days'])} day(s), {result['valid_rows']} valid readings")
    for issue in result["issues"]: print(f"- {issue}",file=sys.stderr)
    return 0 if result["valid_rows"] else 1
if __name__=="__main__": raise SystemExit(main())
