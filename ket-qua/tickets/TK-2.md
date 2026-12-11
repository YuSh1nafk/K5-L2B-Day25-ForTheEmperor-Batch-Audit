# TK-2 · lo4: Car bị co còn khoảng 0,86 lần mọi chiều

- **Mã:** TK-2
- **Batch:** lo4
- **Mức:** nang
- **Trạng thái:** mở
- **Kiểu:** L-SIZE
- **Hiện tượng:** Car trung vị 3,54 × 1,49 × 1,27 m (5 lô khác khoảng 4,05 × 1,73 × 1,50 m), 0/135 Car nằm trong Bảng 4.3, tỉ số với 5 lô 0,87 / 0,86 / 0,85; Cyclist cùng lô bình thường (1,01 / 0,98 / 1,01).
- **Bằng chứng:** `ket-qua/batch_report.json` mục lo4 (`batch_rule_size`); `flags.csv`: E3 là mã nhiều nhất của Car lo4 ở mọi khoảng cách (61% / 47% / 43%), lô khác E2 đứng đầu. Đáy Car −1,70 m bằng trung vị các lô khác nên lỗi co giữ nguyên đáy.
- **Ví dụ:** `s05f09:p1` (`pp_id=949`, Car dài 2,43 m), `s04f07:p22` (`pp_id=823`, 2,85 m), `s03f52:p27` (`pp_id=188`, 2,86 m).
- **Tác động:** Toàn bộ 135 Car của lo4; mỗi box lệch cạnh > 0,2 m nên đều tính là phải sửa nếu Release bản gốc.
- **Đề nghị:** Kiểm tham số kích thước hoặc anchor của lớp Car trong cấu hình xuất lô lo4; thêm kiểm tra tỉ lệ Car trong Bảng 4.3 ≥ 50% trước khi xuất.
- **Đã làm:** `fix_lot.py --class Car --scale-l 1.16 --scale-w 1.16 --scale-h 1.16 --keep-base` (P4) ra `ket-qua/lo4_fixed.json`: Car 4,11 × 1,72 × 1,48 m, 53% trong Bảng 4.3, tỉ số với 5 lô 1,02 / 0,99 / 0,99, hết cảnh báo.
