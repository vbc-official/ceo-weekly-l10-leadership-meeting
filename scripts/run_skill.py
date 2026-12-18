#!/usr/bin/env python3
"""Python runner and input validator for ceo-weekly-l10-leadership-meeting."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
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
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
