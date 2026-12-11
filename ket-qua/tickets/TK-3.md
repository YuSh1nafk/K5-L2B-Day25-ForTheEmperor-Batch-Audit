# TK-3 · Lô lo6 bị dịch cao toàn bộ box theo trục Z (~+0,52 m)

- **Mã:** TK-3
- **Batch:** lo6
- **Mức:** nang
- **Trạng thái:** mở
- **Kiểu:** L-Z
- **Hiện tượng:** Toàn bộ pre-label của `lo6` bị nâng cao hơn mặt đường khoảng `+0,52 m` trên cả Car (`n=128`, `median_base = -1,23 m` so với chuẩn `-1,74 m`, `base - ground_z = +0,52 m`, 78% dính `E2`) lẫn Cyclist (`n=59`, `median_base = -0,89 m` so với chuẩn `-1,56 m`, `base - ground_z = +0,55 m`, 71% dính `E2`).
- **Bằng chứng:** `ket-qua/batch_report.json` (mục `lo6`, rule `batch_rule_base`); `ket-qua/flags.csv` (tỉ lệ cờ `E2` 78% ở Car và 71% ở Cyclist, cao vượt hẳn 5 lô còn lại); góc nhìn bên trên CVAT Task `D25-FORTHEEMPEROR-lo6` cho thấy đáy box lơ lửng rõ trên mặt đất ở nhiều frame khác nhau.
- **Ví dụ:** `s05f41:p5` (`pp_id=311`, Car, 10,3 m, `base=-0,22 m` vs `ground=-1,74 m`); `s01f43:p33` (`pp_id=439`, Car, 14,0 m, `base=-0,73 m` vs `ground=-1,87 m`); `s03f57:p5` (`pp_id=615`, Car, 14,4 m, `base=-0,59 m` vs `ground=-1,73 m`); `s01f56:p35` (`pp_id=163`, Car, 21,4 m, `base=-1,38 m` vs `ground=-1,83 m`).
- **Tác động:** Ảnh hưởng trực tiếp đến toàn bộ 187/192 box Car + Cyclist trong bán kính 50 m của `lo6`. Nếu Release nguyên bản sẽ làm sai tọa độ `z` hàng loạt và phá vỡ 3D IoU.
- **Đề nghị:** Kiểm tra lại tham số độ cao cảm biến (`delta_z` / calib mặt đất) trong pipeline sinh pre-label cho `lo6`, và thêm bước kiểm tra tự động trung vị `base - ground_z` theo class trước khi xuất batch.
- **Đã làm:** Đã chạy `scripts/fix_lot.py data/lo6/prelabel.json --out ket-qua/lo6_fixed.json --dz -0.46` (192 box). Chạy lại `batch_checks.py --fixed ket-qua` xác nhận cờ `lo6:L-Z` đã tắt: Car `median_base` `-1,23 → -1,69 m` (`base - ground_z` `+0,52 → +0,06 m`, `E2` `78% → 29%`), Cyclist `median_base` `-0,89 → -1,35 m` (`base - ground_z` `+0,55 → +0,09 m`, `E2` `71% → 59%`).
