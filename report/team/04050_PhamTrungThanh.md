# Báo cáo cá nhân · Day 25

- MSSV: 04050 · Họ và tên: Pham Trung Thanh · Mã vai: P5 · Nhóm: ForTheEmperor (L2B)
- Lô giữ trên máy: lo6. Vòng 1: lo6 · Vòng 2: lo5 · Vòng 3: lo4 (nhóm bỏ vòng 3)

## Phần việc của tôi

- Điền vai và phần việc trong [`TEAM.md`](../../TEAM.md).
- T1: đo pre-label trên frame `s01f58`, viết [`prelabel_report.md`](../../ket-qua/prelabel_report.md).
- Sửa lo6 (`L-Z`): `fix_lot.py --dz -0.46` cho 192 box → [`lo6_fixed.json`](../../ket-qua/lo6_fixed.json); viết phiếu [TK-3](../../ket-qua/tickets/TK-3.md).
- QC lo4: 8 box, cả 8 OK.
- Soạn slide thuyết trình 5 trang (chỉ bảng và biểu đồ vector, không ảnh): [`present.pdf`](../../ket-qua/present.pdf).

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Sửa pre-label tiết kiệm 65% công | Công sửa 4,90 so với vẽ mới 14,0 trên `s01f58`; tin Car ≤ 20 m có score ≥ 0,85 (6/7 khớp Day 24) | Không tin box score < 0,75 hoặc xa > 25 m |
| Lô của tôi ở vòng 1 | lo6 `L-Z` trên Car và Cyclist | Car đáy trung vị −1,23 m so với chuẩn −1,74 m, đáy − mặt đất +0,52 m, 78% Car dính E2; Cyclist +0,55 m | Hạ cả lô, tính mức hạ từ lô sạch |
| Lô của tôi ở vòng 2 | lo5 `L-NONE` | Không rule nào cảnh báo; Car đáy − mặt đất +0,14 m | Không sửa |
| Lô của tôi ở vòng 3 | Không làm | Nhóm bỏ vòng 3 | lo4 xác minh bằng QC (8/8 OK) |
| Một cảnh báo của script mà tôi cho là nhầm | `checks.py` báo E1 (ngược hướng) cho `p7` ở `s01f58` | `p7` đúng hướng 0° so với Day 24 v1 | Kiểm hướng bằng ảnh camera trước khi sửa |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | `s01f58` `p4` (`pp_id=3`, Car) | Score cao, gần, nhưng ngược hướng 180° so với Day 24 v1 | Xoay 180°; score cao vẫn phải kiểm hướng |

Một điều tôi đổi sau khi tự đối chiếu: mức hạ lo6 là −0,46 chứ không phải −0,52 như báo cáo script, vì ở lô sạch đáy box vốn cao hơn mặt đất khoảng +0,06 m. Hạ đúng −0,52 thì đáy sẽ tụt xuống dưới mặt đường.

## Exit ticket

**1. Lỗi cả lô khác lỗi một box thế nào?**
Lỗi cả lô nâng cả class lên cùng một mức. `L-Z` ở lo6: đáy Car trung vị −1,23 m so với chuẩn −1,74 m, đáy − mặt đất +0,52 m (lô sạch +0,05 đến +0,14), Cyclist +0,55 m; 187/192 box Car và Cyclist bị ảnh hưởng. Người khác xác minh bằng `batch_report.json` mục lo6, rule `batch_rule_base`. Lỗi một box như `p4` ngược hướng ở T1 chỉ xảy ra trên một xe.

**2. Bằng chứng nào cho giữ hay hoàn tác một phép sửa?**
Sau `--dz -0.46`: đáy − mặt đất Car +0,52 → +0,06 m, Cyclist +0,55 → +0,09 m, tỉ lệ E2 Car 78% → 29%, cờ `lo6:L-Z` tắt khi chạy lại `batch_checks.py --fixed ket-qua`. Nếu đáy về âm (box chìm xuống đất) thì hoàn tác và chọn mức hạ nhỏ hơn. Xác minh trên box khác: 13 box lo6 trong mẫu QC, do P1 xem, đều OK.

**3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC thì sao?**
Chọn **Hold** (giữ Hold đến lúc nộp, xem hết cả 7 box và bù từ lô khác cho đủ 60 box). Ghi trường `qc_shortfall` (giải thích thiếu box đủ điều kiện) cùng `verdict: "Hold"` và `root_cause` trong `ket-qua/diagnosis.json`, và ghi rõ số liệu vào `ket-qua/decision.md`.
