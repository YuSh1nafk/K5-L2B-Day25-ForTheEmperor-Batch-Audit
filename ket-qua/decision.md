# Quyết định cho 6 batch · Nhóm ForTheEmperor

Seed QC: `random.seed("ForTheEmperor")` · lệnh: `python scripts/qc_sample.py draw data --group ForTheEmperor --fixed ket-qua --out ket-qua/qc.csv` · số box: 60 (lo1 9 · lo2 10 · lo3 11 · lo4 8 · lo5 9 · lo6 13), rút lúc 17:04 trên tệp cuối (`lo4_fixed.json`, `lo6_fixed.json`, các lô còn lại dùng pre-label gốc). Mỗi lô do người giữ task CVAT của lô đó xem (P1: lo1–2, P2: lo3, P3: lo4, P4: lo5, P5: lo6), không ai QC lô mình đã sửa.

| Batch | Quyết định | Lỗi hàng loạt | Số lỗi `chinh` trong mẫu | Số lỗi `nang` | Nguyên nhân gốc | Số liệu |
|---|---|---|---|---:|---|---|
| lo1 | Hold | L-XY (Cyclist), chưa xác nhận | chờ QC | chờ QC | model | Script: lệch tâm dư Cyclist (+0,16; −0,23) m = 0,28 m, sát ngưỡng 0,25 m; Car không lệch (0,05; −0,07). 4 box mở ở vòng 2 (audit_log) được ghi là box ma, không phải box dịch đều → bằng chứng mâu thuẫn, không sửa cả lô |
| lo2 | Release | L-NONE | chờ QC | chờ QC | | Không rule lô nào cảnh báo; Car 4,39 × 1,83 × 1,56 m (lệch ≤ 8% so với 5 lô); 2 box Car mở ở vòng 2 có xe thật, lệch ≤ 0,3 m |
| lo3 | Release | L-NONE | chờ QC | chờ QC | | Không rule lô nào cảnh báo; Cyclist ngược Car 0,41 (17 cặp) < ngưỡng 0,60 |
| lo4 | Release | L-SIZE (Car), đã sửa | chờ QC | chờ QC | | Car 3,54 × 1,49 × 1,27 m, 0/135 trong Bảng 4.3 → `fix_lot.py --class Car` ×1,16 giữ đáy → 4,11 × 1,72 × 1,48 m (tỉ số với 5 lô 1,02 / 0,99 / 0,99), 0,53 trong Bảng 4.3, hết cảnh báo |
| lo5 | Release | L-NONE | 0 | 1 | | QC 9/9 box: 7 OK, 1 E6 `nang` (box Car tại gốc xe, lỗi model), 1 E3 `nhe`; không mã nào lặp > 30%. Car 4,12 × 1,74 × 1,50 m, đáy − mặt đất +0,14 m |
| lo6 | Release | L-Z (Car, Cyclist), đã sửa | chờ QC | chờ QC | | Đáy − mặt đất Car +0,52 m, Cyclist +0,55 m → `fix_lot.py --dz -0.46` → Car +0,06 m, Cyclist +0,09 m; E2 Car 78% → 32%; hết cảnh báo |

Luật quyết định nhóm dùng: giữ luật trong README. Gợi ý của `qc_sample.py summary`: Hold khi < 8 box QC; Rework khi một mã lỗi `nang`/`chinh` lặp trên > 30% mẫu của lô; còn lại Release. Lô đã sửa và hết cảnh báo chọn Release, không Rework. Box Car ngay tại gốc xe (< 1,5 m từ cảm biến, có ở cả 6 lô, tổng 29 box) là lỗi của model (E6): ghi phiếu lỗi, không làm lô hỏng.

Trạng thái lúc lock (17:23): QC đã chấm lo5 (9 box); các lô còn lại đang được người giữ máy xem, `qc.csv` và cột QC ở bảng trên cập nhật trước `submit-d25`.
