#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="478"
SKILL_SLUG="ceo-weekly-l10-leadership-meeting"
REPO_URL="https://github.com/vbc-official/ceo-weekly-l10-leadership-meeting.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Bảng điểm tuần (Weekly Scorecard)" "5-15 chỉ số vận hành cốt lõi hàng tuần (doanh số, cash, lead, tỷ lệ lỗi, công nợ...) kèm mục tiêu tuần."
  printf '  - %s: %s\n' "Danh sách mục tiêu quý (Rocks)" "Các ưu tiên 90 ngày của từng thành viên ban giám đốc với trạng thái On-track / Off-track."
  printf '  - %s: %s\n' "Danh sách việc tuần trước (To-do List)" "Các cam kết hành động 7 ngày được giao từ kỳ họp trước."
  printf '  - %s: %s\n' "Danh sách vấn đề tồn đọng (Issues List)" "Các nút thắt, xung đột hoặc cơ hội cần ban giám đốc đưa ra quyết định."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Mẫu Agenda Level 10 Meeting 90 phút kèm bộ đếm thời gian từng phần."
  printf '%s\n' "2. [ ] Bảng Scorecard tuần (5-15 chỉ số dẫn dắt) có ngưỡng Xanh/Đỏ rõ ràng."
  printf '%s\n' "3. [ ] Biên bản To-do List 7 ngày và Issues List cập nhật sau mỗi cuộc họp."
  printf '%s\n' "4. [ ] Bảng theo dõi điểm đánh giá chất lượng họp hàng tuần (mục tiêu >= 8/10)."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
