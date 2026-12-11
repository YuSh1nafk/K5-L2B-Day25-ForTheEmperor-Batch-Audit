"""Chọn box để mở theo `ket-qua/audit_plan.md` §3.

Vòng 2 (lô bị script cảnh báo):
  1 box lệch nặng nhất + 2 box lệch nặng tiếp ở frame khác + 1 box ngẫu nhiên.
  Điều kiện: >= 20 điểm LiDAR và cách xe <= 30 m.

Metric per-box dùng đúng đại lượng của `batch_rule_*` đã flag lô:
  xy    phần dư (tâm box - tâm điểm) sau khi trừ bias hướng tâm, chiếu lên vector lệch lô
  size  sai kích thước lớn nhất so với Car 4.42 x 1.80 x 1.55 (ưu tiên box nhỏ)
  z     đáy box - ground_z

Ví dụ:
    python scripts/pick_boxes.py data --lot lo1 --rule xy   --class Cyclist
    python scripts/pick_boxes.py data --lot lo4 --rule size --class Car
    python scripts/pick_boxes.py data --lot lo6 --rule z    --class Car --min-points 150

`--out` ghi danh sách ra CSV để chia cho người mở box.
"""

import argparse
import csv
import json
import math
import random
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import batch_checks as bc  # noqa: E402

REF_CAR = (4.42, 1.80, 1.55)
DEFAULT_SEED = "ForTheEmperor"


def prelabel(lot_dir):
    path = Path(lot_dir) / "prelabel.json"
    return json.loads(path.read_text(encoding="utf-8"))["frames"]


def pp_ids(lot_dir):
    return {(frame, f"p{i + 1}"): box["pp_id"]
            for frame, boxes in prelabel(lot_dir).items()
            for i, box in enumerate(boxes)}


def ui_number(lot_dir, frame, box_id):
    frames = prelabel(lot_dir)
    order = list(frames)
    return sum(len(frames[name]) for name in order[:order.index(frame)]) + int(box_id[1:])


def rows_xy(lot_dir, boxes, label):
    ctx = bc.LotContext(lot_dir, boxes)
    fit = []
    for box in boxes:
        if box["label"] != label:
            continue
        points = ctx.points_in(box)
        rng = math.hypot(box["x"], box["y"])
        if len(points) < 8 or rng < 3:
            continue
        fit.append((box["x"] / rng, box["y"] / rng,
                    box["x"] - points[:, 0].mean(), box["y"] - points[:, 1].mean()))
    if len(fit) < 10:
        raise SystemExit(f"{lot_dir}: quá ít box {label} để fit L-XY")
    a = np.array([[r[0], r[1], 1.0, 0.0] for r in fit])
    bx, *_ = np.linalg.lstsq(a, np.array([r[2] for r in fit]), rcond=None)
    a = np.array([[r[0], r[1], 0.0, 1.0] for r in fit])
    by, *_ = np.linalg.lstsq(a, np.array([r[3] for r in fit]), rcond=None)
    shift = np.array([bx[2], by[3]])
    direction = shift / np.linalg.norm(shift)
    rows = []
    for box in boxes:
        if box["label"] != label:
            continue
        points = ctx.points_in(box)
        rng = math.hypot(box["x"], box["y"])
        if len(points) < 8 or rng < 3:
            continue
        v = np.array([box["x"] - points[:, 0].mean(), box["y"] - points[:, 1].mean()])
        u = np.array([box["x"] / rng, box["y"] / rng])
        residual = np.array([v[0] - (bx[0] * u[0] + bx[1] * u[1]),
                             v[1] - (by[0] * u[0] + by[1] * u[1])])
        rows.append((float(np.dot(residual, direction)), len(points), rng, box))
    return rows, f"res_xy={np.linalg.norm(shift):.2f} m"


def rows_size(lot_dir, boxes, label):
    ctx = bc.LotContext(lot_dir, boxes)
    rows = []
    for box in boxes:
        if box["label"] != label:
            continue
        points = ctx.points_in(box)
        rng = math.hypot(box["x"], box["y"])
        if len(points) < 8 or rng < 3:
            continue
        err = max(abs(box[k] / ref - 1) for k, ref in zip("lwh", REF_CAR))
        rows.append((err if box["l"] < REF_CAR[0] else err * 0.5, len(points), rng, box))
    return rows, "size_err"


def rows_z(lot_dir, boxes, label):
    ctx = bc.LotContext(lot_dir, boxes)
    rows = []
    for box in boxes:
        if box["label"] != label:
            continue
        points = ctx.points_in(box)
        rng = math.hypot(box["x"], box["y"])
        ground = ctx.ground_z(box)
        if len(points) < 8 or rng < 3 or ground is None:
            continue
        rows.append((bc.base(box) - ground, len(points), rng, box))
    return rows, "base_ground"


def pick(lot_dir, rule, label, min_points, max_range, top, seed):
    boxes = bc.read_lot(Path(lot_dir) / "prelabel.json")
    builder = {"xy": rows_xy, "size": rows_size, "z": rows_z}[rule]
    rows, metric_name = builder(lot_dir, boxes, label)
    eligible = [r for r in rows if r[1] >= min_points and 3 <= r[2] <= max_range]
    eligible.sort(key=lambda r: -r[0])
    chosen, frames = [], set()
    for row in eligible:
        frame = row[3]["frame"]
        if frame in frames:
            continue
        frames.add(frame)
        chosen.append(row)
        if len(chosen) == top:
            break
    used = {(r[3]["frame"], r[3]["box_id"]) for r in chosen}
    pool = [r for r in eligible if (r[3]["frame"], r[3]["box_id"]) not in used]
    if pool:
        chosen.append(pool[random.Random(seed).randrange(len(pool))])
    pp = pp_ids(lot_dir)
    result = []
    for i, (score, npoints, rng, box) in enumerate(chosen, 1):
        result.append({
            "seq": i,
            "frame": box["frame"],
            "box_id": box["box_id"],
            "ui": ui_number(lot_dir, box["frame"], box["box_id"]),
            "pp_id": pp[(box["frame"], box["box_id"])],
            "class": box["label"],
            "n_points": npoints,
            "range_m": round(rng, 1),
            "metric": round(score, 2),
            "metric_name": metric_name,
        })
    return result, len(eligible)


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("data", type=Path, help="thư mục data (có lo1…lo6)")
    parser.add_argument("--lot", required=True, help="lo1…lo6")
    parser.add_argument("--rule", required=True, choices=("xy", "size", "z"))
    parser.add_argument("--class", dest="label", required=True, help="Car, Cyclist, Pedestrian…")
    parser.add_argument("--min-points", type=int, default=20)
    parser.add_argument("--max-range", type=float, default=30.0)
    parser.add_argument("--top", type=int, default=3, help="số box lệch nặng ở các frame khác nhau")
    parser.add_argument("--seed", default=DEFAULT_SEED)
    parser.add_argument("--out", type=Path, help="ghi danh sách ra CSV")
    args = parser.parse_args()

    lot_dir = args.data / args.lot
    if not (lot_dir / "prelabel.json").is_file():
        raise SystemExit(f"{lot_dir}: thiếu prelabel.json — mở khóa data trước")
    result, n_eligible = pick(lot_dir, args.rule, args.label, args.min_points,
                              args.max_range, args.top, args.seed)

    print(f"{args.lot} · {args.label} · {args.rule} · n={n_eligible}")
    print(f"{'#':>2} {'frame':8} {'box':4} {'UI':>4} {'pp_id':>5} {'n':>5} {'rng':>5} {'metric':>7}")
    for row in result:
        print(f"{row['seq']:2d} {row['frame']:8} {row['box_id']:4} {row['ui']:4d} "
              f"{row['pp_id']:5d} {row['n_points']:5d} {row['range_m']:5.1f} {row['metric']:7.2f}")

    if args.out:
        fields = ("lot", "seq", "frame", "box_id", "ui", "pp_id", "class",
                  "n_points", "range_m", "metric", "metric_name")
        with args.out.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=fields)
            writer.writeheader()
            for row in result:
                writer.writerow({"lot": args.lot, **row})
        print(f"-> {args.out}")


if __name__ == "__main__":
    main()
