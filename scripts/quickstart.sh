#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="398"
SKILL_SLUG="agr-green-credit-sustainable-loan"
REPO_URL="https://github.com/vbc-official/agr-green-credit-sustainable-loan.git"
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
  printf '  - %s: %s\n' "Mục đích & quy mô vốn vay" "Nhu cầu vốn đầu tư (CAPEX/Vốn lưu động), mục đích sử dụng vốn (dự án xanh cụ thể hay vốn chung gắn với cam kết ESG)."
  printf '  - %s: %s\n' "Hồ sơ pháp lý & E&S" "Giấy phép môi trường/Đăng ký môi trường, chứng nhận VietGAP/GlobalG.A.P/Organic/ISO 14001 hiện có."
  printf '  - %s: %s\n' "Dữ liệu tài chính & dòng tiền" "Báo cáo tài chính 2-3 năm gần nhất, phương án kinh doanh và nguồn trả nợ dự kiến."
  printf '  - %s: %s\n' "Số liệu tác động môi trường" "Lượng điện/nước tiết kiệm dự kiến, lượng phát thải KNK giảm được hoặc diện tích canh tác bền vững mở rộng."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bản Thuyết minh Dự án Tín dụng xanh (Green Project Brief) định lượng tác động môi trường"
  printf '%s\n' "2. [ ] Bảng thiết kế chỉ số KPI và Mục tiêu bền vững (SPTs) cho khoản vay SLL"
  printf '%s\n' "3. [ ] Checklist hồ sơ môi trường bắt buộc theo Thông tư 17/2022/TT-NHNN"
  printf '%s\n' "4. [ ] Mẫu Báo cáo sử dụng vốn và tác động môi trường gửi ngân hàng hàng năm"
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
