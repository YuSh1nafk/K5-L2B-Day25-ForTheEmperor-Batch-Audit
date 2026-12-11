# Báo cáo cá nhân · Day 25

- MSSV: 04064 · Họ và tên: Le Tuan Anh · Mã vai: P4 · Nhóm: ForTheEmperor (L2B)
- Lô giữ trên máy: lo5. Vòng 1: lo5 · Vòng 2: lo4 · Vòng 3: lo3 (nhóm bỏ vòng 3)

## Phần việc của tôi

- Sửa lo4 (`L-SIZE`): `fix_lot.py --class Car` phóng ×1,16 giữ đáy → [`lo4_fixed.json`](../../ket-qua/lo4_fixed.json).
- Rút mẫu QC 60 box bằng `qc_sample.py draw` seed `ForTheEmperor` → [`qc.csv`](../../ket-qua/qc.csv) (lo1 9, lo2 10, lo3 11, lo4 8, lo5 9, lo6 13).
- QC lo5: 9 box, 7 OK, 1 E6 `nang`, 1 E3 `nhe`.
- Viết [`decision.md`](../../ket-qua/decision.md): seed, luật quyết định, bằng chứng từng lô.

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Không đo (P5 làm) | Đọc `prelabel_report.md` | |
| Lô của tôi ở vòng 1 | lo5 `L-NONE` | Car 4,12 × 1,74 × 1,50 m, đáy − mặt đất +0,14 m; Pedestrian chỉ 0,2 trong Bảng 4.3 nhưng n = 10, một chiều lệch | Không sửa; ghi Pedestrian vào báo cáo lỗi model |
| Lô của tôi ở vòng 2 | lo4 `L-SIZE` trên Car | 0/135 Car trong Bảng 4.3, tỉ số 0,87 / 0,86 / 0,85; đáy Car −1,70 m bằng lô khác | Phóng ×1,16 giữ đáy: 4,11 × 1,72 × 1,48 m, 0,53 trong Bảng 4.3 |
| Lô của tôi ở vòng 3 | Không làm | Nhóm bỏ vòng 3 | lo3 xác minh bằng QC (11/11 OK) |
| Một cảnh báo của script mà tôi cho là nhầm | Cờ E3 trên Cyclist lo5 s01f18 p25 | Dài 1,54 m < 1,6 m, chỉ 16 điểm ở 35 m: box xa ít điểm, lệch nhẹ, không phải lỗi lô | Chấm `nhe`, không đổi quyết định |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | lo5 s01f18 p16 (Car) | Box cách cảm biến 1,3 m, nằm trên chính xe thu dữ liệu | Chấm E6 `nang`; lỗi model có ở cả 6 lô (29 box), ghi phiếu TK-4 |

Một điều tôi đổi sau khi tự đối chiếu: lo1 được sửa sau lúc tôi rút mẫu, nên 9 dòng lo1 trong `qc.csv` phải rút lại trên tệp đã sửa. Lần sau nên rút mẫu chỉ khi mọi tệp `lo<n>_fixed.json` đã xong.

## Exit ticket

**1. Lỗi cả lô khác lỗi một box thế nào?**
Lỗi cả lô dời trung vị của cả class. `L-SIZE` ở lo4: Car trung vị 3,54 × 1,49 × 1,27 m, 0/135 trong Bảng 4.3, mọi chiều nhỏ hơn 5 lô khác 13–15%. Lỗi một box như Cyclist lo5 s01f18 p25 dài 1,54 m chỉ là E3 `nhe` trên 1/9 box mẫu, trung vị lo5 vẫn bình thường. Người khác xác minh bằng `batch_report.json` mục lo4 và `qc_sample.py summary` cho lo5.

**2. Bằng chứng nào cho giữ hay hoàn tác một phép sửa?**
Giữ khi chỉ số vào Bảng 4.3 mà không phá chỉ số khác: lo4 Car 0 → 0,53 trong Bảng 4.3, tỉ số với 5 lô 0,87 → 1,02, và `batch_report_sau_sua.json` không báo `L-Z` nhờ `--keep-base`. Nếu phép sửa làm xuất hiện cảnh báo mới thì hoàn tác. Xác minh trên box khác: 8 box lo4 trong mẫu QC, do P5 (người không sửa lô) xem, đều OK.

**3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC thì sao?**
Chọn **Hold**. Luật trong `decision.md` (theo README và gợi ý của `qc_sample.py summary`) cần ít nhất 8 box QC mỗi lô. Ghi ở dòng lô đó trong `ket-qua/decision.md` với lý do "7/8 box QC", và `verdict: Hold` kèm `root_cause` trong `ket-qua/diagnosis.json`.
