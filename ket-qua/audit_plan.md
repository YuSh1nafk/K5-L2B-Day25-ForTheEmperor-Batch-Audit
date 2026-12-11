# Kế hoạch kiểm định · Nhóm ForTheEmperor

Dữ liệu đã xem khi lập kế hoạch: chỉ số box theo class và danh sách frame (`python check_setup.py --data data --counts`). Chưa mở box nào của 6 lô.

| Lô | Frame | Car | Cyclist | Pedestrian | Truck | Bus | Tổng |
|---|---:|---:|---:|---:|---:|---:|---:|
| lo1 | 6 | 142 | 69 | 9 | 0 | 0 | 220 |
| lo2 | 6 | 82 | 34 | 14 | 11 | 4 | 145 |
| lo3 | 6 | 138 | 38 | 7 | 0 | 0 | 183 |
| lo4 | 6 | 135 | 30 | 5 | 0 | 0 | 170 |
| lo5 | 6 | 123 | 49 | 10 | 0 | 0 | 182 |
| lo6 | 6 | 128 | 59 | 5 | 0 | 0 | 192 |

Nhận xét từ số đếm: Car (82–142 box mỗi lô) và Cyclist (30–69) đủ box để kết luận lỗi cả lô. Pedestrian (5–14), Truck (11) và Bus (4) quá ít: chỉ dùng làm bằng chứng phụ, không tự kết luận lỗi cả lô từ các class này. Mọi chỉ số tính **theo class trong từng lô** và so với **trung vị 5 lô còn lại** cùng class, vì cả 6 lô cùng một model.

## 1. Giả thuyết (≥ 3, mỗi giả thuyết có cách bác bỏ)

- **H1 · `L-Z` (sai độ cao):** có ít nhất một lô mà đáy box Car bị dịch đều theo z, vì lỗi độ cao là lỗi cả lô dễ cài nhất và sửa được bằng một phép `--dz`. Chỉ số: trung vị của (đáy box − `ctx.ground_z`) cho Car. **Bác bỏ nếu** ở cả 6 lô trị tuyệt đối của trung vị ≤ 0,15 m **và** chênh lệch với trung vị 5 lô còn lại ≤ 0,10 m.
- **H2 · `L-SIZE` (sai kích thước):** có ít nhất một lô mà kích thước Car bị co giãn đều theo một hệ số. Chỉ số: trung vị dài/rộng/cao của Car chia cho giá trị điển hình 4,42 × 1,80 × 1,55 m, và tỉ lệ box Car nằm trong Bảng 4.3. **Bác bỏ nếu** ở cả 6 lô mọi tỉ số trung vị nằm trong 0,93–1,07 **và** tỉ lệ trong Bảng 4.3 của mỗi lô chênh ≤ 10 điểm % so với trung vị 5 lô còn lại.
- **H3 · `L-XY` (lệch vị trí trên mặt bằng):** có ít nhất một lô mà tâm box Car bị dịch đều theo x/y. Chỉ số: vector trung vị (tâm box − tâm các điểm LiDAR trong box, `ctx.points_in`) cho Car có ≥ 20 điểm. **Bác bỏ nếu** ở cả 6 lô độ dài vector trung vị ≤ 0,15 m, hoặc hướng lệch không nhất quán (dưới 60% box lệch cùng phía với vector trung vị).
- **H4 · `L-YAW` (ngược hướng):** lo1 và lo6 có nhiều Cyclist nhất (69 và 59 box) nên là nơi dễ thấy lỗi ngược hướng Cyclist nhất, nhưng mọi lô đều được đo. Chỉ số: tỉ lệ Cyclist lệch yaw > 135° so với Car gần nhất trong 8 m (`ctx.neighbors`); kiểm tra thêm tỉ lệ Car lệch > 135° so với Car lân cận cùng làn. **Bác bỏ nếu** tỉ lệ đó của mọi lô chênh ≤ 15 điểm % so với trung vị 5 lô còn lại. Nếu chênh nhiều hơn mà chưa xem camera ≥ 2 box thì chỉ là dấu hiệu, chưa phải kết luận.
- **H5 · Lỗi chung của model, không phải lỗi lô:** một độ lệch giống nhau ở cả 6 lô (ví dụ mọi lô đều có đáy Car cao hơn mặt đất khoảng 0,1 m) là lỗi của model. Khi đó ghi vào `model_defect_report.md` và **không** gán `L-*` cho lô nào. **Bác bỏ nếu** độ lệch của một lô vượt ngưỡng ở mục 2 so với trung vị 5 lô còn lại.
- **H6 · lo2 khác cảnh, không phải khác lỗi:** lo2 có ít Car hơn (82) và là lô duy nhất có Truck/Bus, nên phân bố kích thước và độ cao tổng thể sẽ khác các lô khác. Đây là khác biệt về cảnh. **Bác bỏ nếu** sau khi chỉ so Car với Car và Cyclist với Cyclist, lo2 vẫn vượt ngưỡng ở mục 2 (khi đó xét lo2 như H1–H4).

## 2. Thống kê sẽ tính (script)

| Chỉ số | Theo class | So với | Ngưỡng cảnh báo |
|---|---|---|---|
| Trung vị đáy box (z − h/2) | Car, Cyclist (Pedestrian, Truck, Bus làm phụ) | Đáy tham chiếu trong README (Car −1,74; Cyclist −1,56; Pedestrian −1,46; Truck −1,65; Bus −1,73) và trung vị 5 lô còn lại | Lệch tham chiếu > 0,25 m **và** lệch trung vị lô khác > 0,20 m |
| Trung vị (đáy box − `ctx.ground_z`) | Car, Cyclist | 0 m và trung vị 5 lô còn lại | \|trung vị\| > 0,25 m **và** chênh lô khác > 0,20 m |
| Trung vị dài / rộng / cao | Car, Cyclist | Car 4,42 × 1,80 × 1,55 m; trung vị 5 lô còn lại | Tỉ số với lô khác ngoài 0,90–1,10 ở ít nhất một cạnh |
| Tỉ lệ box nằm trong Bảng 4.3 | Car, Cyclist, Pedestrian | Trung vị 5 lô còn lại | Thấp hơn ≥ 20 điểm % |
| Vector trung vị (tâm box − tâm điểm LiDAR trong box) | Car (chỉ box ≥ 20 điểm) | 0 m và các lô khác | Độ dài > 0,25 m **và** ≥ 60% box lệch cùng phía |
| Tỉ lệ Cyclist ngược hướng (> 135° so với Car gần nhất trong 8 m) | Cyclist | Trung vị 5 lô còn lại | Cao hơn ≥ 20 điểm % |
| Tỉ lệ Car ngược hướng so với Car lân cận trong 8 m | Car | Trung vị 5 lô còn lại | Cao hơn ≥ 20 điểm % |
| Tỉ lệ box bị cảnh báo theo mã E1–E8 | Mọi class | Trung vị 5 lô còn lại | Gấp ≥ 2 lần và chênh ≥ 15 điểm % |

Chỉ tính box trong bán kính ngang 50 m (như QC và chấm công sửa). Một class cần ≥ 20 box trong lô thì cảnh báo mới được tính là bằng chứng chính; dưới 20 box chỉ ghi là dấu hiệu.

## 3. Ngân sách 40 lần mở box

T1 đo trên một frame Day 24 của nhóm, không thuộc 6 lô hôm nay, nên T1 không tốn lượt. Nếu T1 lỡ mở box thuộc 6 lô thì ghi vào `audit_log.csv` và trừ vào cột Dự phòng của lô đó.

| Batch | T1 đã mở | Vòng 2 | Vòng 3 | Dự phòng | Tổng |
|---|---:|---:|---:|---:|---:|
| lo1 | 0 | 4 | 2 | 1 | 7 |
| lo2 | 0 | 4 | 2 | 1 | 7 |
| lo3 | 0 | 4 | 2 | 0 | 6 |
| lo4 | 0 | 4 | 2 | 0 | 6 |
| lo5 | 0 | 4 | 2 | 1 | 7 |
| lo6 | 0 | 4 | 2 | 1 | 7 |
| **Cộng** | **0** | **24** | **12** | **4** | **40** |

Dự phòng đặt cho lo1 và lo6 (nhiều Cyclist nhất, cần xem camera nếu nghi `L-YAW`), lo2 (nhiều class nhất) và lo5 (Cyclist nhiều thứ ba). Lô không bị script cảnh báo chỉ dùng 2 lượt ở vòng 2; số lượt thừa chuyển sang lô bị cảnh báo. Mỗi lần chuyển ghi một dòng "thay đổi" ở mục 5.

Cách rút box:

- **Lô bị script cảnh báo (vòng 2):** 1 box có chỉ số lệch nặng nhất trong class bị cảnh báo, chọn box cách xe ≤ 30 m và có ≥ 20 điểm LiDAR để nhìn rõ. Nếu box đó xác nhận lỗi thì mở thêm tối đa 3 box: 2 box lệch nặng tiếp theo ở **frame khác**, và 1 box rút ngẫu nhiên trong class đó (seed `ForTheEmperor`). Mục đích là kiểm lỗi có lặp trên cả lô, không chỉ ở một frame.
- **Lô không bị cảnh báo (vòng 2):** 2 box Car rút ngẫu nhiên (seed `ForTheEmperor`) trong 30 m, ở 2 frame khác nhau, để tránh bỏ sót.
- **Vòng 3 (xác minh sau sửa):** người khác người sửa mở 2 box **chưa mở trước đó**, thuộc class đã sửa, ở frame khác với các box của vòng 2. Lô không sửa: 2 box Cyclist ngẫu nhiên để kiểm H4.
- Mỗi lần mở ghi một dòng `opened=Y` trong `audit_log.csv`, có mã vai, lô, frame, `pp_id`, lý do mở và kết quả. P3 đếm lượt sau mỗi vòng bằng `python scripts/audit_report.py ket-qua/audit_log.csv`.

## 4. Khi nào dừng, khi nào kết luận

- **Script cảnh báo một batch:** mở tối đa 4 box (1 + 3 xác nhận). Xem góc nhìn bên trong CVAT để kiểm độ cao và kích thước, xem ảnh camera để kiểm hướng (`L-YAW` cần ≥ 2 box xem camera). Đo tham số sửa từ trung vị của script, không lấy từ một box. Sau đó sửa cả batch bằng `fix_lot.py`, chạy lại `batch_checks.py` để có `batch_report_sau_sua.json`, rồi xác minh 2 box ở vòng 3.
- **Coi batch không có lỗi hàng loạt** khi script không cảnh báo chỉ số nào ở mục 2 cho Car và Cyclist **và** 2 box ngẫu nhiên không thấy lỗi lặp lại. Ghi `L-NONE`; lỗi lẻ (box ma, thiếu box) ghi vào phiếu lỗi.
- **Kết luận là lỗi hàng loạt** khi cả ba điều sau đúng:
  1. Script cảnh báo trên một class có ≥ 20 box, độ lệch vượt ngưỡng ở mục 2 so với cả tham chiếu lẫn trung vị 5 lô còn lại.
  2. Ít nhất 3/4 box mở ra (ở ≥ 2 frame) có cùng kiểu lệch và cùng chiều.
  3. Sau khi sửa, chỉ số đó về trong ngưỡng, và 2 box xác minh ở vòng 3 đúng.
- **Hold** khi điều 1 đúng nhưng điều 2 không đủ (lỗi chỉ thấy ở 1 frame, hoặc box mâu thuẫn), hoặc class bị cảnh báo có < 20 box, hoặc lô có < 8 box đủ điều kiện QC. Hold phải ghi `root_cause`.
- **Hoàn tác phép sửa** khi chỉ số sau sửa xấu hơn trước, hoặc 1 trong 2 box xác minh tệ hơn bản gốc.
- **Rework** khi `batch_report_sau_sua.json` vẫn cảnh báo lô đó trên class đủ box, độ lệch rõ hơn hẳn các lô khác, và nhóm không tìm được phép sửa đưa chỉ số về ngưỡng. Rework phải ghi `root_cause`.
- **Lệch giống nhau ở cả 6 lô** (H5): ghi lỗi model, lô vẫn Release nếu không còn lỗi riêng.
- **Dừng mở box** khi đã dùng hết lượt của lô (kể cả dự phòng), hoặc khi đã đủ điều kiện kết luận. Tổng toàn nhóm không vượt 40; khi còn ≤ 6 lượt, mọi lần mở thêm phải được P1 đồng ý và ghi lý do.

## 5. Thay đổi sau khóa (ghi giờ và lý do)

-
