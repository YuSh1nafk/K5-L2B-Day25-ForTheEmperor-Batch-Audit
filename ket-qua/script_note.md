# Ghi chú script · Nhóm ForTheEmperor

Script: `src/batch_checks.py` · chạy `python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv`

## 1. Quy tắc đo cả lô bắt được gì, với ngưỡng nào

| Rule | Chỉ số | Ngưỡng | Lô bị cảnh báo |
|---|---|---|---|
| `batch_rule_base` (L-Z) | Trung vị đáy box (`z − h/2`) theo class, so với `REF_BASE` **và** mặt đất quanh box (`ctx.ground_z`) | lệch chuẩn > 0,30 m **và** \|đáy − ground\| > 0,30 m cùng dấu; n ≥ 8 | **lo6**: Car +0,51/+0,52 m; Cyclist +0,67/+0,55 m so với ref/ground |
| `batch_rule_size` (L-SIZE) | Trung vị dài/rộng/cao theo class, so với Bảng 4.3 và trung vị 6 lô | tỉ lệ box trong Bảng 4.3 < 35% **và** ≥ 2 chiều lệch > 10%; n ≥ 8 | **lo4**: Car 0/135 box trong Bảng 4.3, scale 0,87/0,86/0,85 |
| `batch_rule_xy` (L-XY) | Fit `offset = a·radial + b` giữa tâm box và tâm điểm LiDAR trong box; kiểm tra vector dư `b` | \|b\| > 0,25 m; n ≥ 10 | **lo1**: Cyclist lệch (+0,16, −0,23) m; Pedestrian cũng lệch (+0,17, −0,26) nhưng n=7 < 10 nên chỉ là dấu hiệu, xác nhận khi mở box |
| `batch_rule_yaw` (L-YAW) | Tỉ lệ Cyclist lệch yaw > 135° so với Car gần nhất trong 8 m | n ≥ 8 cặp **và** tỉ lệ ≥ 0,60 | không lô nào (cao nhất lo3 0,41) |

Kết quả: **lo1 = L-XY, lo4 = L-SIZE, lo6 = L-Z**; lo2, lo3, lo5 = `L-NONE`.
`flags.csv` có 516 cờ box theo các rule E1–E8 của Day 24, dùng để xem tỉ lệ cảnh báo từng mã.

## 2. Cảnh báo nhầm đã thấy

- Rule mẫu `batch_rule_base` chỉ so trung vị với `REF_BASE` (ngưỡng 0,25 m) đã báo nhầm **lo1, lo3, lo4**: Cyclist/Pedestrian đi trên vỉa hè hoặc gặp nền dốc nên đáy box cao hơn mặt đường, không phải lỗi cả lô. Bản của nhóm yêu cầu thêm điều kiện mặt đất quanh box cùng dấu mới báo.
- **lo5** có 10 Pedestrian với tỉ lệ trong Bảng 4.3 chỉ 0,2 và trung vị dài 0,98 m; đây là mẫu nhỏ, một chiều bị lệch, không đủ bằng chứng kết luận L-SIZE nên script không báo.
- **lo2** có Car trung vị 4,39 × 1,83 × 1,56 m (hơi lớn hơn 5 lô còn lại) nhưng vẫn trong Bảng 4.3 và chỉ lệch ~9%, dưới ngưỡng 10%/2 chiều.

## 3. Thứ script không bắt được, cách nhóm bù

- **L-YAW thật** chỉ là tín hiệu từ LiDAR; Cyclist đi ngược chiều hợp pháp cũng tạo tỉ lệ cao. Nhóm xác nhận bằng ảnh camera ít nhất 2 lần trước khi kết luận (T4).
- **Lỗi lẻ**: box ma (E6), thiếu box (E5), sai class (E4), che khuất (E8) không thành pattern cả lô nên rule lô bỏ qua; nhóm mở box và QC 60 box ở T6 để bắt.
- **Mẫu nhỏ / xa > 50 m**: các class ít box (Bus, Pedestrian) dễ nhiễu; script yêu cầu n ≥ 8–10 và chỉ xét box trong 50 m, phần còn lại nhóm kiểm bằng mắt.
- **Mặt đất thưa điểm**: `ctx.ground_z` trả `None` khi ring 0–4 m có < 12 điểm; các box đó không được dùng làm bằng chứng L-Z.

## 4. Danh sách box cần mở (`--box-candidates`)

Lệnh:

```sh
python src/batch_checks.py data \
  --out ket-qua/batch_report.json \
  --flags ket-qua/flags.csv \
  --box-candidates local/box_candidates.csv
```

Option này dùng **cùng metric với rule đã flag lô**, không thêm rule mới:

| Type | Class chọn | Metric xếp hạng |
|---|---|---|
| `L-Z` | class bị flag có nhiều box nhất | `base − ground`, cùng dấu với trung vị của lô |
| `L-SIZE` | class bị flag có nhiều box nhất | sai kích thước lớn nhất so với 4,42 × 1,80 × 1,55 m (Car) |
| `L-XY` | class bị flag có nhiều box nhất | residual chiếu lên vector lệch của lô, sau fit `offset = a·radial + b` |
| `L-YAW` | Cyclist | góc lệch yaw so với Car gần nhất trong 8 m |
| `L-NONE` | Car | 2 box random, 2 frame khác nhau |

Điều kiện lọc: **≥ 20 điểm LiDAR**, cách xe **3–30 m**. Sau đó lấy:

1. box lệch nặng nhất;
2. 2 box lệch tiếp theo ở **frame khác**;
3. 1 box random, seed `ForTheEmperor`.

Cột CSV: `lot,seq,type,frame,box_id,ui,class,n_points,range_m,metric,metric_name,pp_id`.

Lưu ý:

- `ui` là số thứ tự cộng dồn trong panel Objects của CVAT; `box_id` là `pN`.
- `pp_id` lấy từ `prelabel.json`; lo2 không có `pp_id` nên để trống.
- CSV này chỉ là **gợi ý mở box**. Bằng chứng thật vẫn là `audit_log.csv` với `opened=Y`.
- Box random có thể không lệch; nó là box đối chứng, không phải box phải fail.
