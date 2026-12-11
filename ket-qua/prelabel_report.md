# Pre-label có tiết kiệm công không · Nhóm ForTheEmperor

Frame Day 24 đã đo: `s01f58` · bản CSV sau khi sửa: `local/t1_final.csv` (xuất từ CVAT Job 25, xử lý 10 box đầu theo `pp_id` 0–9) · lệnh: `python scripts/prelabel.py cost local/t1_pre.csv local/t1_final.csv --frame s01f58`

| So sánh | Giữ nguyên | Sửa | Xóa | Thêm | Công sửa (0,3·xóa + 1·thêm + 0,5·sửa) |
|---|---:|---:|---:|---:|---:|
| pre-label → bản bạn sửa | 12 | 2 | 2 | 0 | 1,60 |
| pre-label → Day 24 v1 | 7 | 6 | 3 | 1 | 4,90 |
| bản bạn sửa → Day 24 v1 | 9 | 4 | 1 | 1 | 3,30 |

Vẽ mới toàn bộ tốn 1 × số box (14 box ở Day 24 v1 = 14,0 công). Sửa pre-label so với Day 24 v1 tiết kiệm được: **65,0%** (công sửa 4,90 so với 14,0; riêng lượt xử lý 10 box đầu tốn 1,60 công — sửa `pp_id=3` xoay 180°, sửa `pp_id=5` chiều cao 1,34→1,57 m, xóa 2 box ma `pp_id=8, 9` — giảm công lệch so với Day 24 v1 từ 4,90 xuống 3,30, còn lại 4 lỗi ở các box `pp_id` 11–15, 1 box ma `pp_id=10` và 1 vật thật model bỏ sót).

Một lỗi `checks.py` bắt được: **ngược hướng 180° (`E1`, `R_NGUOC_DAU`) trên `p4` (`pp_id=3`, Car)** và **sai kích thước (`E3`, `R_SIZE`) trên `p11` (`pp_id=10`, Pedestrian)** · Một lỗi nó bỏ sót: **ngược hướng 180° trên 4 xe ở xa/score thấp (`p12`, `p13`, `p15`, `p16`)** và **3 box ma (`p9`, `p10`, `p11`) không có vật thật ở Day 24 v1** (ngoài ra `checks.py` còn báo nhầm `E1` cho `p7` dù `p7` đúng hướng 0°).

## 3 box tôi tin

| Frame | box_id | Class | pp_score | Vì sao tin |
|---|---|---|---|---|
| `s01f58` | `p1` (`pp_id=0`) | Car | 0,96 | Gần (9,3 m), điểm LiDAR dày, khớp hoàn toàn Day 24 v1 (IoU 1,00, lệch tâm 0,00 m, lệch yaw 0,0°). |
| `s01f58` | `p2` (`pp_id=1`) | Car | 0,96 | Gần (9,8 m), khớp hoàn toàn Day 24 v1 (IoU 1,00, lệch tâm 0,00 m, lệch yaw 0,0°). |
| `s01f58` | `p3` (`pp_id=2`) | Car | 0,94 | Khoảng cách trung bình (16,2 m), khớp hình học và hướng hoàn toàn với Day 24 v1 (IoU 1,00, lệch yaw 0,0°). |

## 3 box tôi không tin

| Frame | box_id | Class | pp_score | Vì sao không tin |
|---|---|---|---|---|
| `s01f58` | `p9` (`pp_id=8`) | Cyclist | 0,78 | Ở xa (38,7 m), không khớp vật thể nào trong Day 24 v1 (box ma `E6`), bị `checks.py` gắn thêm cờ `E2`. |
| `s01f58` | `p11` (`pp_id=10`) | Pedestrian | 0,71 | Có `warn=l` và cờ `E3` (`R_SIZE`), không khớp vật thật ở Day 24 v1 (box ma `E6`). |
| `s01f58` | `p15` (`pp_id=14`) | Car | 0,56 | Score thấp, ở xa (29,0 m), lệch tâm 0,69 m và ngược hướng 180° so với Day 24 v1 (bị `checks.py` bỏ sót `E1`). |

Tôi tin model ở **class Car trong khoảng cách ≤ 20 m có `pp_score ≥ 0,85`** vì 6/7 box đạt điều kiện này ở `s01f58` khớp sát vị trí và kích thước với Day 24 v1 (chỉ `p4` ngược hướng 180° nên vẫn cần kiểm hướng bằng camera); ngược lại không tin các box **`pp_score < 0,75` hoặc ở xa > 25 m** vì tỉ lệ ngược đầu (`p12, p13, p15, p16`) và box ma (`p9, p10, p11`) rất cao.
