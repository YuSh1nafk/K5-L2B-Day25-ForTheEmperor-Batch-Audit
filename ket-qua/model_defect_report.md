# Báo cáo lỗi model · Nhóm ForTheEmperor

## 1. Tóm tắt

3/6 lô có lỗi cả lô, mỗi lô một kiểu, đều sửa được bằng một phép biến đổi: **lo1 `L-XY`** (Cyclist và Pedestrian dịch ngang khoảng 0,55 m, `dx -0.36 dy +0.42`), **lo4 `L-SIZE`** (Car co còn khoảng 0,86 lần, phóng ×1,16 giữ đáy), **lo6 `L-Z`** (mọi box nâng khoảng 0,46 m, `dz -0.46`). lo2, lo3, lo5 không có lỗi cả lô. Sau khi sửa, `batch_report_sau_sua.json` không còn cảnh báo lo4 và lo6. lo1 bị rule độ cao báo nhầm `L-Z` (xem mục 5). Ngoài lỗi cả lô, model có 3 kiểu lỗi lẻ ở mọi lô: box ma sát gốc xe (29 box), đáy Cyclist và Pedestrian cao hơn mặt đất, và tỉ lệ cờ E tăng theo khoảng cách.

## 2. Lỗi theo class × khoảng cách × batch

Ô ghi: số box / % box có ít nhất một cờ E / mã E nhiều nhất. Nguồn: `ket-qua/flags.csv` (pre-label gốc, rule E của Day 24) ghép với khoảng cách ngang của box trong `prelabel.json`. Chỉ xét box trong 50 m.

| Batch | Class | < 15 m | 15–30 m | 30–50 m | Nguồn số |
|---|---|---:|---:|---:|---|
| lo1 | Car | 29 / 34% / E2 | 55 / 40% / E2 | 57 / 42% / E2 | flags.csv |
| lo1 | Cyclist | 9 / 78% / E2 | 35 / 66% / E2 | 25 / 32% / E2 | flags.csv; lệch ngang 0,28 m (batch_report) |
| lo2 | Car | 17 / 6% / E2 | 17 / 18% / E2 | 27 / 15% / E2 | flags.csv |
| lo2 | Cyclist | 3 / 0% / – | 16 / 31% / E2 | 11 / 36% / E3 | flags.csv |
| lo3 | Car | 31 / 13% / E2 | 43 / 14% / E2 | 64 / 36% / E2 | flags.csv |
| lo3 | Cyclist | 9 / 44% / E2 | 15 / 33% / E2 | 14 / 43% / E2 | flags.csv |
| lo4 | Car | 28 / **61% / E3** | 51 / **47% / E3** | 56 / **43% / E3** | flags.csv; 0/135 Car trong Bảng 4.3 |
| lo4 | Cyclist | 4 / 75% / E2 | 16 / 62% / E2 | 10 / 10% / E2 | flags.csv |
| lo5 | Car | 29 / 28% / E2 | 36 / 47% / E2 | 58 / 28% / E2 | flags.csv |
| lo5 | Cyclist | 4 / 75% / E2 | 24 / 38% / E2 | 21 / 29% / E2 | flags.csv |
| lo6 | Car | 32 / **91% / E2** | 51 / **63% / E2** | 45 / **71% / E2** | flags.csv; đáy − đất +0,52 m |
| lo6 | Cyclist | 9 / **100% / E2** | 31 / **81% / E2** | 19 / 32% / E2 | flags.csv; đáy − đất +0,55 m |

Đọc bảng: lo6 có E2 cao ở mọi khoảng cách (lỗi độ cao cả lô). lo4 là lô duy nhất có E3 đứng đầu ở Car (lỗi kích thước cả lô). lo1 chỉ có Cyclist lệch; E2 của lo1 Cyclist cao nhưng đáy không đổi sau khi sửa ngang (xem mục 5). Ở các lô sạch, Car gần (< 15 m) có 6–28% cờ, Car xa (30–50 m) 15–36%.

## 3. Nguyên nhân gốc

| Batch | Nguyên nhân (nhãn / model / cảm biến / quy trình) | Bằng chứng |
|---|---|---|
| lo1 | quy trình | Chỉ Cyclist và Pedestrian bị dịch cùng một vector (khoảng 0,55 m) ở 6/6 frame; Car cùng frame không lệch (0,08 m). Cảm biến hay calib lệch thì Car cũng lệch, nên lỗi nằm ở bước hậu xử lý theo class khi xuất lô |
| lo4 | quy trình | Chỉ Car co đều 3 chiều (0,87/0,86/0,85), đáy giữ nguyên −1,70 m, Cyclist bình thường (1,01/0,98/1,01). Một hệ số co áp cho một class là lỗi cấu hình xuất (anchor hoặc scale Car), không phải nhiễu model |
| lo6 | cảm biến | Mọi class nâng cùng khoảng 0,46 m (Car 0,44–0,47, Cyclist 0,43–0,55), mọi khoảng cách, mọi frame: giống sai độ cao lắp LiDAR hoặc calib mặt đất của lô |
| cả 6 lô | model | 29 box Car hoặc Truck ở < 1,5 m từ cảm biến (5/1/6/5/5/7 box theo lô): box ma tại gốc xe. Đáy Cyclist và Pedestrian cao hơn đất +0,03…+0,21 m ở lô sạch (lo5 Pedestrian +0,49 m) |

## 4. So với Day 24

Ở T1 (frame `s01f58`, `prelabel_report.md`), lỗi người và model nặng nhất là **ngược hướng 180°** (`pp_id=3` và 4 xe xa, score thấp) và **box ma** (`pp_id=8, 9, 10`). Hôm nay:

- **Box ma lặp lại**, nhưng ở dạng khác: không ở xa mà **sát gốc xe** (< 1,5 m, 29 box ở cả 6 lô). Rule `rule_points` (E6) của Day 24 không bắt được vì các box này có nhiều điểm (của chính xe thu dữ liệu).
- **Ngược hướng không thành lỗi cả lô**: tỉ lệ Cyclist ngược Car gần nhất cao nhất 0,41 ở lo3, dưới ngưỡng 0,60. Lỗi hướng Day 24 vẫn là lỗi lẻ của model ở box xa, score thấp.
- **Khác nhau:** lỗi Day 24 là lỗi từng box của người gán hoặc model. Lỗi hôm nay là một phép biến đổi áp cho cả lô hoặc cả class (dịch, co, nâng), không phát hiện được khi nhìn từng box mà phải so trung vị giữa các lô.
- **Giống nhau:** Day 24 thấy model kém hơn khi box xa hoặc score thấp. Hôm nay tỉ lệ cờ E của Car ở 30–50 m cũng cao hơn ở < 15 m ở 4/6 lô (lo1, lo2, lo3, lo5).

## 5. Chưa xem

- **QC:** lúc khóa bài mới xem 9/60 box (lo5). 51 box còn lại do người giữ task từng lô xem và cập nhật `qc.csv` trước `submit-d25`.
- **Vòng 3 (xác minh sau sửa):** nhóm bỏ qua. Bằng chứng sau sửa chỉ là số từ script (`batch_report_sau_sua.json`, phần dư lệch, số điểm trong box), chưa mở box xác minh.
- **lo1 sau sửa bị rule độ cao báo `L-Z`:** phép sửa chỉ dịch ngang nên đáy Cyclist vẫn −1,18 m như trước. Rule báo vì mặt đất quanh box ở vị trí mới cao hơn, làm đáy − đất tăng từ 0,21 lên 0,32 m (ngưỡng 0,30 m). lo4 có Cyclist cao y như vậy (−1,14 m) mà không bị sửa: đây là cảnh có Cyclist trên vỉa hè, nhóm coi là báo nhầm. Chưa mở box để kiểm.
- **Truck, Bus, Pedestrian:** quá ít box (Bus 4, Truck 11, Pedestrian 5–14 mỗi lô) nên không kết luận lỗi cả lô cho các class này.
- **Box xa hơn 50 m** không xét.
