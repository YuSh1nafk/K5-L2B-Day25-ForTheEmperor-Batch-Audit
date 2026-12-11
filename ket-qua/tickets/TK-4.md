# TK-4 · Box ma tại gốc xe thu dữ liệu ở cả 6 lô

- **Mã:** TK-4
- **Batch:** lo1–lo6
- **Mức:** chinh
- **Trạng thái:** mở
- **Kiểu:** E6
- **Hiện tượng:** 29 box nằm cách cảm biến < 1,5 m (lo1 5, lo2 1, lo3 6, lo4 5, lo5 5, lo6 7), gần như toàn bộ là Car: model nhận chính xe thu dữ liệu thành vật.
- **Bằng chứng:** Toạ độ box trong `prelabel.json` của 6 lô; QC lo5 (`qc.csv`) có 1 box E6 `nang` đúng kiểu này (box Car tại gốc xe). Rule `rule_points` của Day 24 không bắt được vì box chứa nhiều điểm của chính xe.
- **Ví dụ:** lo1 `s01f59:p40`, lo1 `s03f21:p1`, lo2 `s05f28:p26` (Truck), lo3 `s01f33:p8`, lo4 `s02f06:p27`, lo6 `s01f43:p25`.
- **Tác động:** Mỗi box là một lần xóa (0,3 công); không phải lỗi cả lô nên không đổi quyết định Release của lô nào.
- **Đề nghị:** Lọc điểm thuộc thân xe (hộp quanh gốc toạ độ) trước khi đưa vào model, hoặc bỏ mọi box có tâm < 2 m từ cảm biến khi xuất pre-label.
- **Đã làm:** Không xóa trong `_fixed.json` (nhóm chỉ sửa lỗi cả lô). Ghi ở đây để đội model xử lý.
