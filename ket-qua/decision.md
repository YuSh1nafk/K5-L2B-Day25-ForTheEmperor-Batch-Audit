# Quyết định cho 6 batch · Nhóm ForTheEmperor

Seed QC: `random.seed("ForTheEmperor")` · lệnh: `python scripts/qc_sample.py draw data --group ForTheEmperor --fixed ket-qua --out ket-qua/qc.csv` · số box: 60 (lo1 9 · lo2 10 · lo3 11 · lo4 8 · lo5 9 · lo6 13), rút lại lúc 17:40 sau khi có `lo1_fixed.json` (tệp cuối: `lo1_fixed.json`, `lo4_fixed.json`, `lo6_fixed.json`, các lô còn lại dùng pre-label gốc); chỉ 9 dòng lo1 đổi, 9 dòng lo5 đã xem được giữ nguyên. Người xem theo cột `reviewer` (QC xem chung trên máy P1): P2 lo1–2, P3 lo3, P5 lo4, P4 lo5, P1 lo6; không ai QC lô mình đã sửa (lo1 P1 sửa, lo4 P4 sửa, lo6 P5 sửa).

| Batch | Quyết định | Lỗi hàng loạt | Số lỗi `chinh` trong mẫu | Số lỗi `nang` | Nguyên nhân gốc | Số liệu |
|---|---|---|---|---:|---|---|
| lo1 | Release | L-XY (Cyclist, Pedestrian), đã sửa | 0 | 0 | | Cyclist lệch ngang 0,28 m theo script, 97% cùng hướng ở 6/6 frame, Car không lệch (0,08 m). 4 box vòng 2 bị ghi "box ma" thực ra là box nằm cạnh người đi xe đạp: sau `fix_lot.py --class Cyclist/Pedestrian --dx -0.36 --dy 0.42` số điểm trong 4 box tăng 100→189, 77→104, 27→66, 94→224, trung vị điểm trong box Cyclist 66→132, phần dư lệch 0,28→0,02 m. `batch_report_sau_sua.json` báo `L-Z` ở lo1: báo nhầm vì đáy Cyclist không đổi (−1,18 m) và lo4 có Cyclist cao như vậy (−1,14 m); QC 9/9 box OK |
| lo2 | Release | L-NONE | 0 | 0 | | Không rule lô nào cảnh báo; Car 4,39 × 1,83 × 1,56 m (lệch ≤ 8% so với 5 lô); 2 box Car mở ở vòng 2 có xe thật, lệch ≤ 0,3 m; QC 10/10 box OK |
| lo3 | Release | L-NONE | 0 | 0 | | Không rule lô nào cảnh báo; Cyclist ngược Car 0,41 (17 cặp) < ngưỡng 0,60; QC 11/11 box OK |
| lo4 | Release | L-SIZE (Car), đã sửa | 0 | 0 | | Car 3,54 × 1,49 × 1,27 m, 0/135 trong Bảng 4.3 → `fix_lot.py --class Car` ×1,16 giữ đáy → 4,11 × 1,72 × 1,48 m (tỉ số với 5 lô 1,02 / 0,99 / 0,99), 0,53 trong Bảng 4.3, hết cảnh báo; QC 8/8 box OK |
| lo5 | Release | L-NONE | 0 | 1 | | QC 9/9 box: 7 OK, 1 E6 `nang` (box Car tại gốc xe, lỗi model), 1 E3 `nhe`; không mã nào lặp > 30%. Car 4,12 × 1,74 × 1,50 m, đáy − mặt đất +0,14 m |
| lo6 | Release | L-Z (Car, Cyclist), đã sửa | 0 | 0 | | Đáy − mặt đất Car +0,52 m, Cyclist +0,55 m → `fix_lot.py --dz -0.46` → Car +0,06 m, Cyclist +0,09 m; E2 Car 78% → 32%; hết cảnh báo; QC 13/13 box OK |

Luật quyết định nhóm dùng: giữ luật trong README. Gợi ý của `qc_sample.py summary`: Hold khi < 8 box QC; Rework khi một mã lỗi `nang`/`chinh` lặp trên > 30% mẫu của lô; còn lại Release. Lô đã sửa và hết cảnh báo chọn Release, không Rework. Box Car ngay tại gốc xe (< 1,5 m từ cảm biến, có ở cả 6 lô, tổng 29 box) là lỗi của model (E6): ghi phiếu lỗi, không làm lô hỏng.

Trạng thái lúc lock: QC đã chấm đủ 60/60 box. `qc_sample.py summary`: 0 lỗi `chinh` ở cả 6 lô; 1 lỗi `nang` ở lo5 (E6, box tại gốc xe, lỗi model có ở cả 6 lô, không lặp > 30%) → cả 6 lô giữ Release, không đổi quyết định.


Đổi so với bản trước (17:40, P1): lo1 từ Hold sang Release vì số điểm trong box tăng gấp đôi sau khi dịch, nghĩa là các box "rỗng" ở vòng 2 là box bị lệch chứ không phải box ma. Hold ban đầu không còn cần `root_cause`. Vòng 3 (mở box xác minh sau sửa) nhóm bỏ qua; bằng chứng sau sửa chỉ là số từ script.
