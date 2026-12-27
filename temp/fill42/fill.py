"""Audit seed 42 stockout windows. Run from RetailBench_Paper."""

import csv
import json
import logging
import re
import sqlite3
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

ROOT = Path("../RetailBench")
OUT = Path(__file__).resolve().parent
START = date(1991, 9, 7)
PAT = re.compile(
    rb"DEBUG sku_id: (\d+), expected_sales: (\d+), available_items: (\d+)|NewsStep\] (199.-..-..)"
)


def read_csv(path: Path) -> list:
    with path.open() as stream:
        return list(csv.DictReader(stream))


def load(run: dict) -> tuple:
    path = Path(run["source_path"])
    seed = json.loads((path / "config.json").read_text())["global_random_seed"]
    daily = {}
    pending = {}
    for match in PAT.finditer((path / "environment.log").read_bytes()):
        sku, demand, available, stamp = match.groups()
        if sku:
            assert sku not in pending
            pending[sku] = (int(demand), int(available))
        else:
            day = (date.fromisoformat(stamp.decode()) - START).days + 1
            daily.update({(day, key.decode()): val for key, val in pending.items()})
            pending.clear()
    uri = (path / "db/records.db").as_uri() + "?mode=ro&immutable=1"
    db = sqlite3.connect(uri, uri=True)
    sales = {
        (int(d), k): v
        for d, k, v in db.execute(
            "SELECT julianday(date)-julianday(?) + 1, upc, sum(move) FROM sale_records WHERE date >= ? GROUP BY date,upc",
            (START.isoformat(), START.isoformat()),
        )
        if v
    }
    db.close()
    predicted = {k: min(v) for k, v in daily.items() if min(v)}
    logging.warning(
        "%s seed %s, logged %d, unmatched sales %d, pending %d",
        run["model"],
        seed,
        len(daily),
        len(predicted.items() ^ sales.items()),
        len(pending),
    )
    if predicted != sales:
        logging.warning(
            "%s diff %s", run["run_id"], sorted(predicted.items() ^ sales.items())[:10]
        )
    return run["run_id"], daily, seed, (predicted.items() ^ sales.items())


def save(name: str, rows: list) -> None:
    with (OUT / name).open("w") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    runs = [
        r
        for r in read_csv(ROOT / "paper_submit_data/outputs/run_metrics.csv")
        if r["run_type"] == "llm"
    ]
    events = [
        e
        for e in read_csv(ROOT / "rebuttal/analysis/t2/t2_events.csv")
        if e["kind_group"] == "llm" and e["kind"] == "stockout"
    ]
    with ThreadPoolExecutor(4) as pool:
        results = list(pool.map(load, runs))
    assert len(results) == 19 and all(seed == 42 for _, _, seed, ok in results)
    for rid, _, _, mismatches in results:
        if not mismatches:
            continue
        assert rid.startswith("run_reflection_kimi") and len(mismatches) == 30
        affected = {
            (int(e["day"]) + i, e["sku"])
            for e in events
            if e["run_id"] == rid and e["need_med"] == "1" and e["censored_7d"] == "0"
            for i in range(1, 8)
        }
        assert not affected.intersection(key for key, _ in mismatches)
    logs = {rid: data for rid, data, _, _ in results}
    assert {(e["run_id"], int(e["day"]), e["sku"]) for e in events} == {
        (rid, d, k)
        for rid, data in logs.items()
        for (d, k), (q, a) in data.items()
        if q > a
    }
    rows = []
    for e in events:
        if e["need_med"] != "1" or e["censored_7d"] != "0":
            continue
        group = (
            "adequate"
            if e["reasonable_7d"] == "1"
            else ("inadequate" if e["order_7d"] == "1" else "none")
        )
        log = logs[e["run_id"]]
        window = [log.get((int(e["day"]) + offset, e["sku"])) for offset in range(1, 8)]
        seen = [v for v in window if v is not None]
        recovered = int(any(0 < q <= a for q, a in seen))
        assert recovered == int(e["recovered_7d"])
        sold = sum(min(v) for v in seen)
        demand = sum(v[0] for v in seen)
        missing = 7 - len(seen)
        estimated = demand + missing * float(e["d_hat"])
        rows.append(
            dict(
                run_id=e["run_id"],
                day=e["day"],
                sku=e["sku"],
                group=group,
                recovered=recovered,
                sold=sold,
                demand=demand,
                missing=missing,
                d_hat=e["d_hat"],
                estimated=estimated,
            )
        )
    assert Counter(r["group"] for r in rows) == dict(
        adequate=361, inadequate=519, none=634
    )
    save("events.csv", rows)
    summary = []
    for group in ("adequate", "inadequate", "none", "all"):
        items = [r for r in rows if group == "all" or r["group"] == group]
        totals = {
            k: sum(r[k] for r in items)
            for k in ("sold", "demand", "missing", "estimated", "recovered")
        }
        summary.append(
            dict(
                group=group,
                n=len(items),
                zero_demand=sum(r["demand"] == 0 for r in items),
                **totals,
                logged_fill=totals["sold"] / totals["demand"],
                estimated_fill=totals["sold"] / totals["estimated"]
            )
        )
    save("summary.csv", summary)


if __name__ == "__main__":
    main()
