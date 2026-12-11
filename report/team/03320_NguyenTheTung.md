# Báo cáo cá nhân · Day 25

- MSSV: 03320 · Họ và tên: Nguyen The Tung · Mã vai: P2 · Nhóm: ForTheEmperor (L2B)
- Lô giữ trên máy: lo3. Vòng 1: lo3 · Vòng 2: lo1, lo2 · Vòng 3: lo6 (nhóm bỏ vòng 3)

## Phần việc của tôi

- Viết 4 rule đo cả lô trong [`src/batch_checks.py`](../../src/batch_checks.py) (`batch_rule_base`, `batch_rule_size`, `batch_rule_xy`, `batch_rule_yaw`), chạy ra [`batch_report.json`](../../ket-qua/batch_report.json), [`flags.csv`](../../ket-qua/flags.csv) (516 cờ) và viết [`script_note.md`](../../ket-qua/script_note.md).
- Thêm `--box-candidates`: xếp box theo đúng chỉ số của rule đã cảnh báo lô (lệch nặng nhất, 2 box ở frame khác, 1 box ngẫu nhiên seed `ForTheEmperor`) để nhóm không phải tự lọc 119 box.
- Vòng 2: mở 4 box Cyclist lo1 và 2 box Car lo2, ghi vào [`audit_log.csv`](../../ket-qua/audit_log.csv).
- QC lo1 (9 box) và lo2 (10 box), cả 19 box OK.

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Không đo (P5 làm) | Dùng mốc trong `prelabel_report.md` | Đặt ngưỡng rule cao hơn lệch tự nhiên của model |
| Lô của tôi ở vòng 1 | lo3 `L-NONE` | Không rule nào cảnh báo; tỉ lệ Cyclist ngược hướng Car 0,41 (17 cặp) < ngưỡng 0,60 | Không sửa, chỉ mở 2 box ngẫu nhiên |
| Lô của tôi ở vòng 2 | lo1 `L-XY` trên Cyclist; lo2 sạch | lo1: script đo Cyclist lệch (+0,16, −0,23) m, n = 65; 4 box mở ra lệch 0,27–0,54 m. lo2: 2 Car có xe thật, lệch ≤ 0,3 m | Báo P1 số lệch để sửa cả lô lo1 |
| Lô của tôi ở vòng 3 | Không làm | Nhóm bỏ vòng 3 | lo6 xác minh bằng QC (13/13 OK) |
| Một cảnh báo của script mà tôi cho là nhầm | Rule mẫu `batch_rule_base` báo `L-Z` ở lo1, lo3, lo4 | Chỉ so đáy box với `REF_BASE`; Cyclist, Pedestrian đi trên vỉa hè hoặc nền dốc nên đáy cao hơn mặt đường | Thêm điều kiện mặt đất quanh box cùng dấu và > 0,30 m; còn lại chỉ lo6 bị báo |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | 4 box Cyclist lo1 tôi ghi "box ma" (s01f29 p9, s01f59 p18, s05f39 p36, s01f59 p3) | Sau khi cả lô dịch dx −0,36, dy +0,42, số điểm trong 4 box tăng 100→189, 77→104, 27→66, 94→224 | Box không ma mà nằm lệch cạnh người; sửa cả lô thay vì xóa box |

Một điều tôi đổi sau khi tự đối chiếu: `batch_rule_xy` chỉ tính điểm nằm trong box nên đo hụt khoảng một nửa độ lệch (0,28 m so với khoảng 0,55 m). Lấy thẳng số của script để sửa thì chỉ gỡ được nửa lỗi; cần lặp lại phép đo sau mỗi lần sửa.

## Exit ticket

**1. Lỗi cả lô khác lỗi một box thế nào?**
Lỗi cả lô là cùng một vector lệch, lặp trên đa số box của một class qua nhiều frame. Ví dụ `L-XY` ở lo1: tâm box Cyclist lệch khỏi tâm điểm LiDAR (+0,16, −0,23) m trên n = 65 box, 97% cùng hướng ở 6/6 frame, trong khi Car cùng lô chỉ lệch 0,08 m và các lô khác ≤ 0,07 m. Người khác chạy `python src/batch_checks.py data` và đọc `evidence` của lo1 là thấy số này. Lỗi một box thì không cùng hướng, ví dụ box ma (E6) rải rác ở mọi lô.

**2. Bằng chứng nào cho giữ hay hoàn tác một phép sửa?**
Giữ khi chỉ số của rule về gần lô sạch: lệch dư Cyclist lo1 0,28 → 0,02 m, trung vị số điểm trong box 66 → 132. Lần sửa đầu theo đúng số script (−0,16, +0,23) còn dư 0,18 m cùng hướng nên không giữ. Xác minh trên box khác: 2 box Cyclist lo1 trong mẫu QC chưa ai mở ở vòng 2 (s03f49 p33, s05f39 p16) đều OK khi xem trên tệp đã sửa.

**3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC thì sao?**
Chọn **Hold**, vì luật cần ít nhất 8 box QC mỗi lô (`qc_sample.py summary` cũng gợi ý Hold khi < 8). Ghi ở dòng lô đó trong `ket-qua/decision.md` kèm lý do "7/8 box QC", và `verdict: Hold` kèm `root_cause` trong `ket-qua/diagnosis.json`.
