# Báo cáo cá nhân · Day 25

- MSSV: 04036 · Họ và tên: Nguyen Minh Duc · Mã vai: P3 · Nhóm: ForTheEmperor (L2B)
- Lô giữ trên máy: lo4. Vòng 1: lo4 · Vòng 2: lo3 · Vòng 3: lo1, lo2 (nhóm bỏ vòng 3)

## Phần việc của tôi

- Giữ task CVAT lo4 và đọc báo cáo script cho lo4 ở vòng 1.
- Vòng 2 lo3: lô sạch, đối chiếu số của script với các lô khác.
- QC lo3: 11 box (Car, Cyclist, Pedestrian ở 6 frame), cả 11 OK.
- Nhật ký mở box và sửa, báo cáo lỗi model, phiếu lỗi: lúc gộp cuối buổi nhóm chuyển cho P1 ghi vào [`audit_log.csv`](../../ket-qua/audit_log.csv), [`fix_log.csv`](../../ket-qua/fix_log.csv), [`model_defect_report.md`](../../ket-qua/model_defect_report.md).

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Cùng P5 đọc kết quả đo `s01f58` | Sửa pre-label tiết kiệm 65% công so với vẽ mới | Không tin box score < 0,75 hoặc xa > 25 m |
| Lô của tôi ở vòng 1 | lo4 `L-SIZE` trên Car | Car trung vị 3,54 × 1,49 × 1,27 m, 0/135 box trong Bảng 4.3, tỉ số với 5 lô 0,87 / 0,86 / 0,85 | Phóng Car cả lô, kiểm xem có cần giữ đáy |
| Lô của tôi ở vòng 2 | lo3 `L-NONE` | Không rule nào cảnh báo; Cyclist ngược hướng Car 0,41 (17 cặp) < 0,60 | Không sửa |
| Lô của tôi ở vòng 3 | Không làm | Nhóm bỏ vòng 3 | lo1, lo2 xác minh bằng QC (19/19 OK) |
| Một cảnh báo của script mà tôi cho là nhầm | `L-Z` ở lo4 với rule mẫu chỉ so `REF_BASE` | Cyclist lo4 đáy trung vị −1,14 m, cao hơn chuẩn, nhưng là người đi trên vỉa hè; mặt đất quanh box cũng cao | Rule của nhóm thêm điều kiện mặt đất nên lo4 không còn bị báo `L-Z` |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | Không có ở lo3 | Mọi box mở và QC ở lo3 đều OK | |

Một điều tôi còn phân vân: tôi không giữ được nhật ký trong lúc làm, nên số lượt mở box chỉ được ghi lại lúc cuối. Nhóm dùng 10/40 lượt theo `audit_log.csv`; nếu ghi ngay từng lượt thì ngân sách sẽ rõ hơn khi chia vòng.

## Exit ticket

**1. Lỗi cả lô khác lỗi một box thế nào?**
Lỗi cả lô làm lệch cùng một chỉ số trên gần hết box của một class. Ví dụ `L-SIZE` ở lo4: Car trung vị 3,54 × 1,49 × 1,27 m, 0/135 box nằm trong Bảng 4.3, trong khi Car ở 5 lô còn lại khoảng 4,1 × 1,7 × 1,5 m. Người khác xác minh bằng `python src/batch_checks.py data`, mục lo4, rule `batch_rule_size`. Một box sai kích thước lẻ (như Cyclist dài 1,54 m ở lo5, E3 `nhe`) không kéo trung vị cả lô đi.

**2. Bằng chứng nào cho giữ hay hoàn tác một phép sửa?**
Với lo4: trước sửa 0/135 Car trong Bảng 4.3, tỉ số với 5 lô 0,87 / 0,86 / 0,85; sau `--scale ×1,16 --keep-base` còn 4,11 × 1,72 × 1,48 m, 0,53 trong Bảng 4.3, tỉ số 1,02 / 0,99 / 0,99. Giữ đáy vì đáy Car −1,70 m đã bằng các lô khác; nếu phóng quanh tâm thì đáy sẽ tụt xuống dưới mặt đất và `L-Z` sẽ báo. Xác minh trên box khác: 8 box lo4 trong mẫu QC (6 Car, 2 Cyclist) đều OK.

**3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC thì sao?**
Chọn **Hold**, vì chưa đủ 8 box QC tối thiểu mỗi lô. Ghi ở `ket-qua/decision.md` (dòng lô đó, lý do 7/8 box) và `verdict: Hold` kèm `root_cause` trong `ket-qua/diagnosis.json`.
