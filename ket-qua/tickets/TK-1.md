# TK-1 · lo1: Cyclist và Pedestrian bị dịch ngang khoảng 0,55 m

- **Mã:** TK-1
- **Batch:** lo1
- **Mức:** nang
- **Trạng thái:** mở
- **Kiểu:** L-XY
- **Hiện tượng:** Tâm box Cyclist lệch khỏi tâm điểm LiDAR (+0,16; −0,23) m theo `batch_rule_xy`, 97% box lệch cùng hướng ở 6/6 frame; Car cùng lô chỉ lệch 0,08 m, các lô khác 0,01–0,07 m.
- **Bằng chứng:** `ket-qua/batch_report.json` mục lo1 (`residual_shift_cyclist` [0.16, -0.23], n=65); `audit_log.csv` 4 dòng lo1 vòng 2 (P2) ghi các box trông như box ma, tức box nằm cạnh người đi xe đạp. Sau khi dịch `dx -0.36 dy +0.42`, số điểm trong box Cyclist trung vị tăng 66 → 132, phần dư lệch còn 0,02 m.
- **Ví dụ:** `s01f29:p9` (`pp_id=56`, 100 → 189 điểm sau sửa), `s01f59:p18` (`pp_id=923`, 77 → 104), `s05f39:p36` (`pp_id=576`, 27 → 66), `s01f59:p3` (`pp_id=707`, 94 → 224).
- **Tác động:** 69 Cyclist và 9 Pedestrian. Cyclist chỉ rộng khoảng 0,6 m nên lệch 0,55 m làm box gần như không chồng lên vật, IoU BEV thấp: mọi box sẽ tính là phải sửa (E7) nếu Release bản gốc.
- **Đề nghị:** Kiểm bước hậu xử lý theo class khi xuất lô (offset riêng cho lớp người và xe đạp). Thêm kiểm tra tự động: phần dư (tâm box − tâm điểm) theo class phải ≤ 0,1 m trước khi xuất.
- **Đã làm:** `fix_lot.py --class Cyclist --dx -0.36 --dy 0.42`, rồi `--class Pedestrian` cùng tham số, ra `ket-qua/lo1_fixed.json` (78 box).
