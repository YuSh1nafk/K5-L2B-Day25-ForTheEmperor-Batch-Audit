# Báo cáo cá nhân · Day 25

- MSSV: 03350 · Họ và tên: Hoang Duy Vuong · Mã vai: P1 · Nhóm: ForTheEmperor (L2B)
- Lô giữ trên máy: lo1, lo2. Vòng 1: lo1, lo2 · Vòng 2: lo6 · Vòng 3: lo5 (nhóm bỏ vòng 3)

## Phần việc của tôi

- Viết [kế hoạch kiểm định](../../ket-qua/audit_plan.md): 6 giả thuyết có ngưỡng bác bỏ, chia ngân sách 40 lượt (4 + 2 mỗi lô, 4 dự phòng), luật chọn box và luật kết luận.
- Vòng 2 lo6: mở 4 box từ `--box-candidates` (s05f41 p5, s01f43 p33, s03f57 p5, s04f47 p19), xác nhận box nổi trên mặt đường; tính mức hạ dz −0,46 m.
- Sửa lo1 (`L-XY`): `fix_lot.py --class Cyclist` rồi `--class Pedestrian`, dx −0,36, dy +0,42 → [`lo1_fixed.json`](../../ket-qua/lo1_fixed.json).
- Viết [`diagnosis.json`](../../ket-qua/diagnosis.json), [`fix_log.csv`](../../ket-qua/fix_log.csv), [`model_defect_report.md`](../../ket-qua/model_defect_report.md), phiếu [TK-1](../../ket-qua/tickets/TK-1.md), [TK-2](../../ket-qua/tickets/TK-2.md), [TK-4](../../ket-qua/tickets/TK-4.md); rút lại mẫu QC cho lo1 sau khi sửa.
- QC lo6 (13 box, cả 13 OK); khóa bài `lock-d25`.

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Không đo (P5, P3 làm) | Đọc [`prelabel_report.md`](../../ket-qua/prelabel_report.md) để lấy mốc lệch tự nhiên của model | Dùng mốc này làm ngưỡng trong kế hoạch |
| Lô của tôi ở vòng 1 | lo1 `L-XY` trên Cyclist; lo2 `L-NONE` | lo1: script đo Cyclist lệch (+0,16, −0,23) m, n = 65, Car không lệch (0,08 m). lo2: không rule nào cảnh báo, Car 4,39 × 1,83 × 1,56 m | lo1: mở box Cyclist lệch nhất; lo2: 2 box ngẫu nhiên |
| Lô của tôi ở vòng 2 | lo6 `L-Z`, mọi class | Đáy − mặt đất Car +0,52 m, Cyclist +0,55 m (lô sạch +0,05 đến +0,14). Box #170 nổi 1,51 m. Đáy Car cao hơn 5 lô khác 0,47 m | Hạ dz −0,46 (không dùng −0,52 vì lô sạch vốn cao +0,06): Car còn +0,06 m, E2 Car 78% → 32% |
| Lô của tôi ở vòng 3 | Không làm | Nhóm bỏ vòng 3, chỉ có số sau sửa từ script | Box lo5 xác minh bằng QC thay thế |
| Một cảnh báo của script mà tôi cho là nhầm | `L-Z` ở lo1 sau khi sửa | Phép sửa chỉ dịch ngang; đáy Cyclist trung vị giữ −1,18 m. Đáy − mặt đất tăng 0,21 → 0,32 m chỉ vì mặt đất quanh box đổi, vượt ngưỡng 0,30 có 0,02 m. lo4 Cyclist không sửa cũng ở −1,14 m | Ghi lý do trong `decision.md`; QC 3 box Cyclist lo1 đều OK |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | 4 box Cyclist lo1 ghi "box ma" ở vòng 2 | Sau khi dịch, số điểm trong box tăng 100→189, 77→104, 27→66, 94→224: box không ma mà nằm lệch cạnh người | Đưa cả lô vào sửa, không xóa box |

Một điều tôi đổi sau khi tự đối chiếu: lo1 từ Hold sang Release. Script chỉ đo được nửa độ lệch (0,28 so với khoảng 0,55 m) vì chỉ tính điểm trong box, nên lần sửa đầu (−0,16, +0,23) còn dư 0,18 m cùng hướng; phải lặp đến (−0,36, +0,42) dư mới còn 0,02 m.

## Exit ticket

**1. Lỗi cả lô khác lỗi một box thế nào?**
Lỗi cả lô là cùng một độ lệch, cùng chiều, lặp trên hầu hết box của một class qua nhiều frame; lỗi một box thì rải rác và không cùng hướng. Ví dụ `L-Z` ở lo6: trung vị đáy − mặt đất của Car là +0,52 m, trong khi 5 lô còn lại chỉ +0,05 đến +0,14 m. Người khác xác minh bằng `python src/batch_checks.py data` (trường `base_minus_ground` của lo6). Ngược lại, 29 box Car nằm ngay trên xe thu dữ liệu (< 1,5 m từ cảm biến) có ở cả 6 lô với số lượng nhỏ: đó là lỗi box của model (E6, phiếu TK-4), không làm lô nào hỏng.

**2. Bằng chứng nào cho giữ hay hoàn tác một phép sửa?**
Giữ khi chỉ số về gần lô sạch mà không làm hỏng chỉ số khác. Với lo1: độ lệch dư của Cyclist 0,28 → 0,02 m và trung vị điểm trong box 66 → 132 (gấp đôi), Car không đổi. Hoàn tác khi chỉ số xấu đi hoặc lệch dư còn cùng hướng (lần sửa đầu dư 0,18 m nên tôi không giữ). Xác minh trên box khác: mẫu QC rút ngẫu nhiên từ `lo1_fixed.json` có 3 box Cyclist (s01f59 p18, s03f49 p33, s05f39 p16), cả 3 chấm OK; 2 box sau chưa ai mở ở vòng 2 nên là kiểm độc lập.

**3. Lô sau sửa chỉ còn 7 box đủ điều kiện QC thì chọn gì, ghi ở đâu?**
Chọn **Hold**: luật nhóm (theo README, ghi trong `decision.md`) cần ít nhất 8 box QC mỗi lô, 7 box chưa đủ để Release. Ghi ở dòng lô đó trong `ket-qua/decision.md` (cột quyết định và lý do "7/8 box QC") và `verdict` = `Hold` kèm `root_cause` trong `ket-qua/diagnosis.json`; số box lấy từ `qc_sample.py summary`.
