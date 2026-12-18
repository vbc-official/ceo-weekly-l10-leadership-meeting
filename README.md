# Điều hành cuộc họp ban giám đốc hằng tuần theo chuẩn Level 10 Meeting

> **Nhóm chuyên môn:** Chiến lược CEO, Quản trị & Khởi nghiệp | **Kho độc lập:** `vbc-official/ceo-weekly-l10-leadership-meeting` | **Giấy phép:** MIT

Chuẩn hóa cuộc họp giao ban lãnh đạo hằng tuần kéo dài đúng 90 phút theo khung Level 10 Meeting (EOS), giúp ban giám đốc theo sát chỉ số sức khỏe, xử lý dứt điểm vấn đề gốc rễ (IDS) và chấm dứt tình trạng họp dài lan man.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Điều hành cuộc họp ban giám đốc hằng tuần theo chuẩn Level 10 Meeting** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Cuộc họp ban giám đốc hiện tại thường xuyên kéo dài 2-3 tiếng nhưng không ra được quyết định hành động cụ thể.
- Các trưởng bộ phận liên tục báo cáo vòng vo, né tránh vấn đề cốt lõi hoặc mang chuyện cá nhân vào cuộc họp chung.
- CEO muốn thiết lập kỷ luật vận hành đồng bộ hàng tuần theo hệ thống EOS (Entrepreneurial Operating System).

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `ceo-weekly-l10-leadership-meeting` để thực hiện: Điều hành cuộc họp ban giám đốc hằng tuần theo chuẩn Level 10 Meeting."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Điều hành cuộc họp ban giám đốc hằng tuần theo chuẩn Level 10 Meeting."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Điều hành cuộc họp ban giám đốc hằng tuần theo chuẩn Level 10 Meeting."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Khung điều hành doanh nghiệp EOS (Entrepreneurial Operating System - Gino Wickman, sách Traction).
- Phương pháp xử lý vấn đề IDS (Identify - Discuss - Solve) tập trung tìm nguyên nhân gốc rễ và chốt người chịu trách nhiệm.
- Quy chế phối hợp điều hành giữa Tổng Giám đốc và các Giám đốc chức năng.

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Bảng điểm tuần (Weekly Scorecard)** | 5-15 chỉ số vận hành cốt lõi hàng tuần (doanh số, cash, lead, tỷ lệ lỗi, công nợ...) kèm mục tiêu tuần. |
| **Danh sách mục tiêu quý (Rocks)** | Các ưu tiên 90 ngày của từng thành viên ban giám đốc với trạng thái On-track / Off-track. |
| **Danh sách việc tuần trước (To-do List)** | Các cam kết hành động 7 ngày được giao từ kỳ họp trước. |
| **Danh sách vấn đề tồn đọng (Issues List)** | Các nút thắt, xung đột hoặc cơ hội cần ban giám đốc đưa ra quyết định. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Bảng điểm tuần (Weekly Scorecard)": "<5-15 chỉ số vận hành cốt lõi hàng tuần (doanh số>",
  "Danh sách mục tiêu quý (Rocks)": "<Các ưu tiên 90 ngày của từng thành viên ban giám>",
  "Danh sách việc tuần trước (To-do List)": "<Các cam kết hành động 7 ngày được giao từ kỳ họp>",
  "Danh sách vấn đề tồn đọng (Issues List)": "<Các nút thắt, xung đột hoặc cơ hội cần ban giám >"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Khởi động nhanh - Segue (5 phút)
  - Bắt đầu họp đúng giờ tuyệt đối (ví dụ 8:30 thứ Hai), không chờ người đến muộn.
  - Mỗi thành viên chia sẻ nhanh 01 tin vui công việc và 01 tin vui cá nhân trong tuần để tạo năng lượng tích cực.

### Bước 2: Rà soát Scorecard và Rocks (10 phút)
  - Đọc nhanh từng chỉ số trong Scorecard (5 phút): chỉ đánh dấu On-track hoặc Off-track; mọi chỉ số Off-track lập tức đẩy xuống Issues List, không giải thích dài dòng tại bước này.
  - Điểm danh Rocks 90 ngày (5 phút): mỗi người báo cáo On-track hay Off-track; các Rock Off-track cũng đẩy thẳng xuống Issues List.

### Bước 3: Cập nhật Khách hàng/Nhân sự và Rà soát To-do tuần trước (10 phút)
  - Chia sẻ nhanh 1-2 phản hồi nổi bật từ khách hàng và nhân sự (5 phút) để lãnh đạo không rời xa thực tế.
  - Kiểm tra danh sách To-do tuần trước (5 phút): đánh dấu Done hoặc Not Done; mục tiêu tỷ lệ hoàn thành To-do đạt từ 90% trở lên.

### Bước 4: Giải quyết vấn đề theo quy trình IDS (60 phút)
  - Sắp xếp thứ tự ưu tiên chọn 3 vấn đề quan trọng nhất trong Issues List để xử lý trước (không giải quyết theo thứ tự từ trên xuống một cách máy móc).
  - Áp dụng nghiêm ngặt 3 bước IDS: Identify (tìm đúng nguyên nhân gốc, tránh nói triệu chứng) - Discuss (thảo luận thẳng thắn, không lặp lại ý đã nói) - Solve (chốt giải pháp, 01 người làm và hạn chót 7 ngày).

### Bước 5: Kết thúc và chấm điểm cuộc họp - Conclude (5 phút)
  - Đọc lại toàn bộ To-do mới chốt trong 7 ngày tới để đảm bảo mọi người hiểu giống nhau.
  - Chốt các thông điệp cần truyền thông xuống nhân viên (Cascading Messages) và chấm điểm cuộc họp từ 1-10 (nếu dưới 8 điểm phải nêu lý do để cải thiện).

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Phân bổ thời gian chuẩn 90 phút: 5p Segue + 5p Scorecard + 5p Rocks + 5p Headlines + 5p To-do + 60p IDS + 5p Conclude.
- Tỷ lệ hoàn thành To-do tuần đạt chuẩn >= 90% (nếu thường xuyên dưới 80% là dấu hiệu giao việc quá tải hoặc thiếu kỷ luật).
- Quy tắc 1-Owner: Mọi To-do chốt sau bước IDS chỉ có duy nhất 01 người chịu trách nhiệm chính.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Dành 40-50 phút đầu để báo cáo và tranh luận ngay tại bước Scorecard/Rocks, khiến phần IDS chỉ còn 15 phút.
- [!] Thảo luận vòng vo ở bước Discuss mà không xác định rõ vấn đề gốc rễ ở bước Identify.
- [!] Kết thúc họp với nhiều lời hứa chung chung ('sẽ xem xét', 'sẽ phối hợp') thay vì To-do cụ thể có hạn hoàn thành 7 ngày.

### Checklist đầu ra bắt buộc
- [ ] Mẫu Agenda Level 10 Meeting 90 phút kèm bộ đếm thời gian từng phần.
- [ ] Bảng Scorecard tuần (5-15 chỉ số dẫn dắt) có ngưỡng Xanh/Đỏ rõ ràng.
- [ ] Biên bản To-do List 7 ngày và Issues List cập nhật sau mỗi cuộc họp.
- [ ] Bảng theo dõi điểm đánh giá chất lượng họp hàng tuần (mục tiêu >= 8/10).

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/ceo-weekly-l10-leadership-meeting.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\ceo-weekly-l10-leadership-meeting` (Windows) hoặc `~/.gemini/config/plugins/ceo-weekly-l10-leadership-meeting` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/ceo-weekly-l10-leadership-meeting/` vào `.agents/skills/ceo-weekly-l10-leadership-meeting` hoặc `.claude/skills/ceo-weekly-l10-leadership-meeting`.

### Cấu trúc tệp trong Repository
```text
ceo-weekly-l10-leadership-meeting/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/ceo-weekly-l10-leadership-meeting/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
