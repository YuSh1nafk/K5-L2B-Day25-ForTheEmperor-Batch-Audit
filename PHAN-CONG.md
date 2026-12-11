# Phân công & workflow · Day 25 · Nhóm 5 người

> Tóm tắt từ README, `ngay-25/lab-25.md`, TEAM, RUBRIC, SUBMISSION. Điền tên thật vào `TEAM.md` (có MSSV); file này chỉ để cả nhóm nhìn chung.

## 1. Bài này là gì (30 giây)

- Nhóm nhận **6 lô pre-label** (`lo1`…`lo6`, box 3D do PointPillars vẽ). Mỗi lô **có thể** mắc 1 **lỗi cả lô**: `L-YAW`, `L-SIZE`, `L-Z`, `L-XY`, `L-OTHER` hoặc không lỗi `L-NONE`.
- Cả nhóm chỉ được **mở 40 box** (mỗi lần mở = 1 dòng `opened=Y` trong `audit_log.csv`). Chạy script thì miễn phí.
- Cách làm: **script đo cả lô → chỉ mở box đáng ngờ → sửa cả lô bằng 1 phép dịch/xoay/co giãn → đo lại → QC 60 box → quyết định Release / Hold / Rework** cho từng lô.
- Báo lỗi cả lô ở lô **không** có lỗi thì bị trừ điểm ⇒ mọi kết luận phải có **số**.
- **3 hạn Git:** push `audit_plan.md` **trước 15:00** · tag `lock-d25` lúc **17:25** · tag `submit-d25` sau phản biện.

## 2. Vai trò

| Mã | Vai | Chịu trách nhiệm chính (đầu ra) | Ngồi máy |
| --- | --- | --- | --- |
| **P1** | Trưởng nhóm / Hướng dẫn | `audit_plan.md`, luật quyết định, mã lỗi, nguyên nhân gốc, `diagnosis.json`, `report/team/group_report.md` | Máy A: task CVAT `lo1`, `lo2` |
| **P2** | Script (người quen code nhất) | `src/batch_checks.py`, `script_note.md`, `batch_report.json`, `batch_report_sau_sua.json`, chạy `fix_lot.py` | Máy B: task CVAT `lo3`, là máy chạy script |
| **P3** | Nhật ký | `audit_log.csv`, `fix_log.csv`, đếm ngân sách 40, `model_defect_report.md`, ≥ 3 `tickets/TK-*.md` | Máy C: task CVAT `lo4` |
| **P4** | QC | Rút mẫu & tổng hợp `qc.csv` (≥ 60 box, ≥ 8/lô), `decision.md` | Máy D: task CVAT `lo5` |
| **P5** | Điều phối / Git / Slide | Nhắc giờ, đổi vòng, đúng tên tệp, chạy `labkit --checkpoint`, push + tag, `prelabel_report.md` (T1), `present.pdf` | Máy E: task CVAT `lo6` |

Quy tắc chung: **làm lô nào thì ngồi máy giữ task lô đó**, không tạo lại task. Trong mọi nhật ký ghi **mã vai** (P1…P5), không ghi tên thật. Ai cũng viết báo cáo cá nhân `report/team/<MSSV>_<HoTen>.md` + 3 câu exit ticket.

### Không có máy chung: chia sẻ qua git

Mỗi người chạy CVAT riêng trên máy mình, không có server hay máy chung. Thay vào đó:

- **Mọi máy đều mở đủ gói vào `data/`** (`labkit.vault unlock` mở cả 6 lô). Dữ liệu `data/` không đưa lên git, nhưng ai cũng có đủ để chạy script. Chỉ phần **task CVAT** là chia theo máy.
- **Việc của "máy chung" làm trên máy P2** (chạy `batch_checks.py`) và **máy P4** (rút mẫu QC). Rút mẫu dùng seed là mã nhóm nên máy nào rút cũng ra cùng danh sách.
- **Tệp trong `ket-qua/` đi qua git:** người tạo tệp commit + push lên `main`, người cần thì `git pull`. `.gitignore` đã cho phép `lo<n>_fixed.json`, `batch_report*.json`, `flags.csv`, `audit_log.csv`, `fix_log.csv`, `qc.csv`, `diagnosis.json`.
- **Tránh xung đột khi nhiều người cùng sửa một tệp:** mỗi tệp dùng chung chỉ có **một người ghi**. `audit_log.csv` và `fix_log.csv` do **P3** ghi; `qc.csv` do **P4** ghi. Người khác gửi dòng của mình vào chat nhóm (đúng cột của mẫu), người giữ tệp chép vào rồi push.
- Luôn `git pull --rebase` trước khi push.

## 3. Chuẩn bị TRƯỚC giờ lab (ai cũng làm)

| Ai | Việc |
| --- | --- |
| P5 | Tạo fork public `K5-<Level>-DAY25-<TenNhom>-Batch-Audit`, mời 4 bạn làm collaborator, gửi URL |
| Tất cả | Clone fork → `python -m venv .venv` → kích hoạt → `pip install -r requirements.txt` → `python check_setup.py` |
| Tất cả | Bật CVAT local (`http://localhost:8080`). Ai không chạy được Docker thì ngồi cặp với người khác |
| Tất cả | Tải `d25-lots.enc` (164 MB) về thư mục repo (KHÔNG commit) |
| P2 | Đọc trước `src/batch_checks.py`, `scripts/fix_lot.py -h` |
| P1 | Đọc trước bảng lỗi + bảng Release/Hold/Rework trong README và RUBRIC |

## 4. Workflow theo từng chặng

### 14:00–14:10 · Nhận lô, chia máy
- **Tất cả:** khi coach đọc mật khẩu → `python -m labkit.vault unlock d25-lots.enc --out data`.
- **Mỗi máy** tạo task cho đúng lô mình giữ:
  - Máy A (P1): `python scripts/prelabel.py create --group <NHOM> --lot 1 --lot 2 --host http://localhost:8080 --user <tk>`
  - Máy B (P2): `--lot 3` · Máy C (P3): `--lot 4` · Máy D (P4): `--lot 5` · Máy E (P5): `--lot 6`
- **Mỗi máy:** `python check_setup.py --data data --cvat-url http://localhost:8080` phải thấy đủ 6 lô trong `data/`.
- **P5:** điền `TEAM.md` (mã nhóm, MSSV, mã vai, ai giữ lô nào) và tạo thư mục `ket-qua/tickets`, `local/`.

### 14:10–14:40 · T1 · Đo mốc đối chiếu (trên 1 frame Day 24, không phải 6 lô)
- **P5 + P3:** chạy pre-label Day 14 cho frame, tạo task 1 frame, sửa 10 box đầu theo `pp_id`, chạy 3 lệnh `prelabel.py cost` → điền `ket-qua/prelabel_report.md`.
- **P2:** song song bắt đầu viết thêm `batch_rule_*` trong `src/batch_checks.py` (không chờ T3).
- **P1 + P4:** `python check_setup.py --data data --counts`, nháp kế hoạch T2.

### 14:40–15:00 · T2 · Kế hoạch (HẠN 15:00)
- **P1** viết `ket-qua/audit_plan.md`: giả thuyết bác bỏ được bằng số, chỉ số đo, cách chọn box, khi nào dừng, chia 40 lượt.
- Gợi ý chia ngân sách: **6 lượt/lô × 6 = 36 + 4 dự phòng** (mỗi lô: ~1 box mở ban đầu + tối đa 3 box xác nhận + ≥ 2 box xác minh sau sửa).
- **P5:** `python -m labkit --checkpoint plan` → commit → **push trước 15:00**, kiểm tra lại trên GitHub.

### 15:00–15:50 · T3 · Script đo cả lô
- **P2** (chính) viết các `batch_rule_*` theo từng class × từng lô:
  1. Trung vị dài/rộng/cao + tỉ lệ nằm trong Bảng 4.3 → `L-SIZE`
  2. Trung vị đáy box và lệch so với `ctx.ground_z` → `L-Z`
  3. Lệch tâm box so với tâm điểm LiDAR bên trong (`ctx.points_in`) → `L-XY`
  4. Tỉ lệ Cyclist ngược hướng > 135° so với Car gần nhất trong 8 m (`ctx.neighbors`) → `L-YAW`
  5. Tỉ lệ cảnh báo theo mã E1–E8
- **P1** hỗ trợ: so mỗi chỉ số với lô khác và Bảng 4.3, đặt ngưỡng.
- **P3, P4, P5** (người chưa quen code): mở `batch_report.json` khi có, lập bảng tóm tắt 6 lô cho vòng 1; P3 chuẩn bị `audit_log.csv`, `fix_log.csv` từ `templates/`.
- Chạy: `python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv`
- **P2** viết `script_note.md` (chỗ script có thể bỏ sót / cảnh báo nhầm). **P5:** `python -m labkit --checkpoint script`.

### 15:50–16:45 · T4 · Mở box, sửa, xác minh (3 vòng, xoay lô)

| Vòng | P1 | P2 | P3 | P4 | P5 |
| --- | --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script (~15') | lo1, lo2 | lo3 | lo4 | lo5 | lo6 |
| 2 · Mở box và sửa (~25') | lo6 | lo1, lo2 | lo3 | lo4 | lo5 |
| 3 · Xác minh sau sửa (~15') | lo5 | lo6 | lo1, lo2 | lo3 | lo4 |

- **Vòng 1:** đọc `evidence` trong `batch_report.json` cho lô mình, ghi giả thuyết `L-*` + số (chưa mở box nếu chưa cần).
- **Vòng 2:** sang máy giữ task lô đó, mở box có lý do (mỗi lần mở → 1 dòng `opened=Y`), nghi lỗi cả lô thì mở thêm tối đa 3 box. Đo tham số rồi sửa:
  `python scripts/fix_lot.py data/lo<n>/prelabel.json --out ket-qua/lo<n>_fixed.json --dz <giá trị>`
  Ghi 1 dòng `fix_log.csv` (tham số, lý do, phạm vi, số box, chỉ số trước/sau).
- **Vòng 3:** người mới mở lại **≥ 2 box khác** để xác minh, ghi `audit_log.csv`. Chỉ số xấu đi → hoàn tác, đưa bản thử ra `local/`.
- **P3** suốt T4: đếm lượt soi, báo nhóm khi gần 40. `python scripts/audit_report.py ket-qua/audit_log.csv`
- **Người sửa ở vòng 2** commit + push `ket-qua/lo<n>_fixed.json` ngay sau khi sửa.
- **Cuối T4 — P2:** `git pull` để lấy mọi `lo<n>_fixed.json` →
  `python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json` → **P5:** `labkit --checkpoint audit`.

### 16:45–17:10 · T5 · Báo cáo lỗi model
- **P3** (chính) viết `model_defect_report.md`: bảng class × khoảng cách × lô có số, nguyên nhân gốc, đối chiếu ≥ 2 điểm yếu Day 24.
- **P1, P3, P5** mỗi người viết ≥ 1 phiếu `ket-qua/tickets/TK-1..3.md` (1 vấn đề/phiếu, có số + frame/box).
- **P4 + P2:** song song rút mẫu QC (bước T6) để tiết kiệm thời gian, nếu tệp `_fixed` đã chốt.

### 17:10–17:25 · T6 · QC và quyết định (HẠN 17:25)
- **P4** `git pull` (lấy đủ `lo<n>_fixed.json` cuối) rồi trên máy mình: `python scripts/qc_sample.py draw data --group <NHOM> --fixed ket-qua --out ket-qua/qc.csv` → push `qc.csv` → chia danh sách theo lô cho người giữ máy từng lô (P1: lo1–2, P2: lo3, P3: lo4, P4: lo5, P5: lo6). Mọi người gửi kết quả QC cho P4 điền vào `qc.csv`.
- **Tất cả:** tìm box theo `frame` + `box_id` → lấy `pp_id` trong JSON → xem trong CVAT; điền `reviewer`, `OK` hoặc mã E + mức. **Không sửa** `lot_sha256`.
- **P4:** `python scripts/qc_sample.py summary ket-qua/qc.csv --data data --fixed ket-qua` → viết `decision.md` (seed, lý do).
- **P1:** điền `ket-qua/diagnosis.json` đủ 6 lô (`final_file` = `lo<n>_fixed.json` hoặc `""`; Hold/Rework phải có `root_cause`). Lô < 8 box QC → Hold + `qc_shortfall`.
- **P5:** khóa bài:
  ```sh
  git add TEAM.md src ket-qua
  python -m labkit --checkpoint lock
  git commit -m "Lock Day 25 audit"
  git tag lock-d25
  git push --atomic origin HEAD refs/tags/lock-d25
  ```

### 17:25–18:00 · T7–T8 · Đáp án, phản biện, nộp
- **T7 – Tất cả:** mỗi người ghi 1 "điều tôi bỏ sót" cho slide 4.
- **T8 – P1** trình bày 3', **P2 + P3** trả lời câu hỏi có số (dẫn `audit_log.csv`, `batch_report.json`, `qc.csv`). Khi nhóm mình chất vấn nhóm bạn: P4 + P5 chuẩn bị 4 câu, ≥ 2 câu dẫn số.
- Đổi quyết định → **P1** ghi `ket-qua/verdict_revised.json` (Hold/Rework phải có `root_cause`). KHÔNG sửa `diagnosis.json`.
- **P5** làm `ket-qua/present.pdf` 5 slide (chỉ bảng/biểu đồ, không ảnh camera/CVAT/BEV):
  1. Lô hỏng + số liệu · 2. Ngân sách đã dùng · 3. Script đúng/nhầm · 4. Quyết định, nguyên nhân gốc, điều bỏ sót · 5. Bài học về tin model.
- **P1** hoàn tất `report/team/group_report.md`. **Mỗi người** viết `report/team/<MSSV>_<HoTen>.md` + 3 câu exit ticket.
- **P5:** `git add ket-qua report/team` → `labkit --checkpoint submit` → commit → tag `submit-d25` → push. **Mỗi người tự nộp URL fork lên LMS.**

## 5. Checklist đầu ra & người giữ

| Tệp | Người giữ | Hạn |
| --- | --- | --- |
| `TEAM.md` | P5 | 14:10 |
| `ket-qua/prelabel_report.md` | P5 (+P3) | 14:40 |
| `ket-qua/audit_plan.md` | P1 | **push < 15:00** |
| `src/batch_checks.py`, `batch_report.json`, `flags.csv`, `script_note.md` | P2 | 15:50 |
| `audit_log.csv`, `fix_log.csv` | P3 (mọi người ghi) | 16:45 |
| `lo<n>_fixed.json`, `batch_report_sau_sua.json` | P2 (người vòng 2 tạo) | 16:45 |
| `model_defect_report.md`, `tickets/TK-*.md` (≥ 3) | P3 | 17:10 |
| `qc.csv`, `decision.md` | P4 | 17:25 |
| `diagnosis.json` | P1 | 17:25 |
| tag `lock-d25` | P5 | **17:25** |
| `present.pdf`, `verdict_revised.json` (nếu đổi) | P5 / P1 | sau T8 |
| `group_report.md` | P1 | sau T8 |
| `report/team/<MSSV>_<HoTen>.md` | mỗi người | sau T8 |
| tag `submit-d25` + nộp LMS | P5 / mỗi người | sau T8 |

## 6. Điều cần nhớ để không mất điểm

- Ngân sách: vượt 40 thì mỗi 5 lượt trừ 1 điểm. Box mở xác minh cũng tính; QC thì không.
- Không kết luận lỗi cả lô khi chỉ có vài box → chọn **Hold**. Lô đã sửa tốt → **Release**, đừng Rework.
- Lệch giống nhau ở **mọi** lô = lỗi của model → ghi báo cáo lỗi model, lô vẫn Release.
- Không commit `d25-lots.enc`, `data/`, ảnh, LiDAR, mật khẩu.
- Mỗi tag chỉ đặt **một lần**; chạy `labkit --checkpoint` trước khi tag.
