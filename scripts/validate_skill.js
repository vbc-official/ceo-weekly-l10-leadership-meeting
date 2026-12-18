#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
  "id": "478",
  "slug": "ceo-weekly-l10-leadership-meeting",
  "title": "Điều hành cuộc họp ban giám đốc hằng tuần theo chuẩn Level 10 Meeting",
  "description": "Chuẩn hóa cuộc họp giao ban lãnh đạo hằng tuần kéo dài đúng 90 phút theo khung Level 10 Meeting (EOS), giúp ban giám đốc theo sát chỉ số sức khỏe, xử lý dứt điểm vấn đề gốc rễ (IDS) và chấm dứt tình trạng họp dài lan man.",
  "category": "Chiến lược CEO, Quản trị & Khởi nghiệp",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Bảng điểm tuần (Weekly Scorecard)",
      "detail": "5-15 chỉ số vận hành cốt lõi hàng tuần (doanh số, cash, lead, tỷ lệ lỗi, công nợ...) kèm mục tiêu tuần."
    },
    {
      "field": "Danh sách mục tiêu quý (Rocks)",
      "detail": "Các ưu tiên 90 ngày của từng thành viên ban giám đốc với trạng thái On-track / Off-track."
    },
    {
      "field": "Danh sách việc tuần trước (To-do List)",
      "detail": "Các cam kết hành động 7 ngày được giao từ kỳ họp trước."
    },
    {
      "field": "Danh sách vấn đề tồn đọng (Issues List)",
      "detail": "Các nút thắt, xung đột hoặc cơ hội cần ban giám đốc đưa ra quyết định."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Khởi động nhanh - Segue (5 phút)",
      "actions": [
        "Bắt đầu họp đúng giờ tuyệt đối (ví dụ 8:30 thứ Hai), không chờ người đến muộn.",
        "Mỗi thành viên chia sẻ nhanh 01 tin vui công việc và 01 tin vui cá nhân trong tuần để tạo năng lượng tích cực."
      ]
    },
    {
      "stepTitle": "Rà soát Scorecard và Rocks (10 phút)",
      "actions": [
        "Đọc nhanh từng chỉ số trong Scorecard (5 phút): chỉ đánh dấu On-track hoặc Off-track; mọi chỉ số Off-track lập tức đẩy xuống Issues List, không giải thích dài dòng tại bước này.",
        "Điểm danh Rocks 90 ngày (5 phút): mỗi người báo cáo On-track hay Off-track; các Rock Off-track cũng đẩy thẳng xuống Issues List."
      ]
    },
    {
      "stepTitle": "Cập nhật Khách hàng/Nhân sự và Rà soát To-do tuần trước (10 phút)",
      "actions": [
        "Chia sẻ nhanh 1-2 phản hồi nổi bật từ khách hàng và nhân sự (5 phút) để lãnh đạo không rời xa thực tế.",
        "Kiểm tra danh sách To-do tuần trước (5 phút): đánh dấu Done hoặc Not Done; mục tiêu tỷ lệ hoàn thành To-do đạt từ 90% trở lên."
      ]
    },
    {
      "stepTitle": "Giải quyết vấn đề theo quy trình IDS (60 phút)",
      "actions": [
        "Sắp xếp thứ tự ưu tiên chọn 3 vấn đề quan trọng nhất trong Issues List để xử lý trước (không giải quyết theo thứ tự từ trên xuống một cách máy móc).",
        "Áp dụng nghiêm ngặt 3 bước IDS: Identify (tìm đúng nguyên nhân gốc, tránh nói triệu chứng) - Discuss (thảo luận thẳng thắn, không lặp lại ý đã nói) - Solve (chốt giải pháp, 01 người làm và hạn chót 7 ngày)."
      ]
    },
    {
      "stepTitle": "Kết thúc và chấm điểm cuộc họp - Conclude (5 phút)",
      "actions": [
        "Đọc lại toàn bộ To-do mới chốt trong 7 ngày tới để đảm bảo mọi người hiểu giống nhau.",
        "Chốt các thông điệp cần truyền thông xuống nhân viên (Cascading Messages) và chấm điểm cuộc họp từ 1-10 (nếu dưới 8 điểm phải nêu lý do để cải thiện)."
      ]
    }
  ],
  "rules": [
    "Phân bổ thời gian chuẩn 90 phút: 5p Segue + 5p Scorecard + 5p Rocks + 5p Headlines + 5p To-do + 60p IDS + 5p Conclude.",
    "Tỷ lệ hoàn thành To-do tuần đạt chuẩn >= 90% (nếu thường xuyên dưới 80% là dấu hiệu giao việc quá tải hoặc thiếu kỷ luật).",
    "Quy tắc 1-Owner: Mọi To-do chốt sau bước IDS chỉ có duy nhất 01 người chịu trách nhiệm chính."
  ],
  "pitfalls": [
    "Dành 40-50 phút đầu để báo cáo và tranh luận ngay tại bước Scorecard/Rocks, khiến phần IDS chỉ còn 15 phút.",
    "Thảo luận vòng vo ở bước Discuss mà không xác định rõ vấn đề gốc rễ ở bước Identify.",
    "Kết thúc họp với nhiều lời hứa chung chung ('sẽ xem xét', 'sẽ phối hợp') thay vì To-do cụ thể có hạn hoàn thành 7 ngày."
  ],
  "checklist": [
    "Mẫu Agenda Level 10 Meeting 90 phút kèm bộ đếm thời gian từng phần.",
    "Bảng Scorecard tuần (5-15 chỉ số dẫn dắt) có ngưỡng Xanh/Đỏ rõ ràng.",
    "Biên bản To-do List 7 ngày và Issues List cập nhật sau mỗi cuộc họp.",
    "Bảng theo dõi điểm đánh giá chất lượng họp hàng tuần (mục tiêu >= 8/10)."
  ]
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function renderFullPlaybook(payload) {
  const val = validateInput(payload || {});
  const out = [
    `# Playbook: [${SKILL_SPEC.id}] ${SKILL_SPEC.title}`,
    `Ready: ${val.ready} (${val.readinessPercent}%)`,
    "",
    "## Steps",
  ];
  SKILL_SPEC.workflowSteps.forEach((s, i) => {
    out.push(`${i + 1}. ${s.stepTitle}`);
    s.actions.forEach((a) => out.push(`   - ${a}`));
  });
  out.push("", "## Rules");
  SKILL_SPEC.rules.forEach((r) => out.push(`- ${r}`));
  return out.join("\n");
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
