#!/usr/bin/env python3
"""Python runner and input validator for agr-green-credit-sustainable-loan."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "398",
  "slug": "agr-green-credit-sustainable-loan",
  "title": "Chuẩn bị hồ sơ tiếp cận Tín dụng xanh và khoản vay liên kết bền vững",
  "description": "Hướng dẫn doanh nghiệp nông nghiệp và Hợp tác xã chuẩn bị hồ sơ kỹ thuật, bộ chỉ số KPI bền vững (SPTs) và báo cáo đánh giá môi trường - xã hội (E&S) để tiếp cận các gói Tín dụng xanh (Green Loan) hoặc Khoản vay liên kết bền vững (SLL) với lãi suất ưu đãi từ ngân hàng.",
  "category": "Nông nghiệp, OCOP, HTX & ESG Xanh",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Mục đích & quy mô vốn vay",
      "detail": "Nhu cầu vốn đầu tư (CAPEX/Vốn lưu động), mục đích sử dụng vốn (dự án xanh cụ thể hay vốn chung gắn với cam kết ESG)."
    },
    {
      "field": "Hồ sơ pháp lý & E&S",
      "detail": "Giấy phép môi trường/Đăng ký môi trường, chứng nhận VietGAP/GlobalG.A.P/Organic/ISO 14001 hiện có."
    },
    {
      "field": "Dữ liệu tài chính & dòng tiền",
      "detail": "Báo cáo tài chính 2-3 năm gần nhất, phương án kinh doanh và nguồn trả nợ dự kiến."
    },
    {
      "field": "Số liệu tác động môi trường",
      "detail": "Lượng điện/nước tiết kiệm dự kiến, lượng phát thải KNK giảm được hoặc diện tích canh tác bền vững mở rộng."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Phân biệt và chọn cấu trúc vay: Green Loan vs Sustainability-Linked Loan (SLL)",
      "actions": [
        "Chọn Green Loan (Tín dụng xanh) nếu khoản vay dùng 100% cho một dự án xanh cụ thể (lắp điện mặt trời, xây nhà máy tái chế phụ phẩm, mở rộng vùng trồng hữu cơ).",
        "Chọn Sustainability-Linked Loan (SLL) nếu vay vốn lưu động/mở rộng chung nhưng doanh nghiệp cam kết đạt các chỉ tiêu bền vững (KPIs/SPTs) để được giảm lãi suất (thường giảm 0.1% - 0.5%/năm)."
      ]
    },
    {
      "stepTitle": "Đối chiếu dự án với Danh mục Phân loại xanh và quy định Thông tư 17/2022/TT-NHNN",
      "actions": [
        "Kiểm tra dự án có thuộc các lĩnh vực xanh được ưu tiên (Năng lượng tái tạo, Nông nghiệp bền vững/hữu cơ, Quản lý nước bền vững, Kinh tế tuần hoàn) và không gây hại đáng kể (DNSH) đến các mục tiêu môi trường khác.",
        "Hoàn thiện bộ hồ sơ đánh giá rủi ro môi trường (ĐTM/Giấy phép môi trường/Đăng ký môi trường) theo yêu cầu thẩm định bắt buộc của Thông tư 17/2022/TT-NHNN."
      ]
    },
    {
      "stepTitle": "Thiết lập KPI và Mục tiêu hiệu suất bền vững (SPTs) nếu vay SLL",
      "actions": [
        "Chọn 2-3 chỉ số KPI cốt lõi, đo lường được và có ý nghĩa với ngành (ví dụ: tăng tỷ lệ vùng nguyên liệu đạt GlobalG.A.P từ 30% lên 60%; giảm cường độ phát thải CO2e/tấn sản phẩm 15% trong 3 năm).",
        "Xây dựng cơ chế báo cáo tiến độ hàng năm (có thể kèm xác nhận bên thứ ba SPO/Verification nếu khoản vay lớn)."
      ]
    },
    {
      "stepTitle": "Lập Đề án sử dụng vốn xanh và Mô hình tài chính trả nợ",
      "actions": [
        "Soạn Thuyết minh dự án nêu rõ lợi ích kép: hiệu quả tài chính (tăng biên lợi nhuận, tiết kiệm chi phí năng lượng) và lợi ích môi trường - xã hội định lượng.",
        "Chuẩn bị tài sản bảo đảm hoặc hợp đồng bao tiêu đầu ra uy tín để tăng điểm xếp hạng tín dụng."
      ]
    },
    {
      "stepTitle": "Nộp hồ sơ ngân hàng và thiết lập quy trình báo cáo phân bổ vốn",
      "actions": [
        "Làm việc với khối Khách hàng doanh nghiệp / Ban Tín dụng xanh của ngân hàng để thẩm định song song phương án tài chính và tiêu chí xanh.",
        "Thiết lập sổ theo dõi giải ngân tách bạch (Ring-fencing) đảm bảo 100% tiền vay Green Loan chi đúng hạng mục xanh đã cam kết."
      ]
    }
  ],
  "rules": [
    "4 Trụ cột của Green Loan (GLP): (1) Sử dụng vốn cho dự án xanh đủ điều kiện; (2) Quy trình đánh giá & chọn lọc dự án; (3) Quản lý dòng tiền giải ngân tách bạch; (4) Báo cáo tác động môi trường định kỳ.",
    "Cơ chế thưởng/phạt lãi suất của SLL (Margin Ratchet): Nếu đạt đủ các SPTs hàng năm, lãi suất vay giảm `delta` (ví dụ -0.25%/năm); nếu không đạt, lãi suất giữ nguyên hoặc tăng nhẹ theo thỏa thuận.",
    "Tuân thủ Thông tư 17/2022/TT-NHNN: Mọi dự án đầu tư xin vay vốn tại ngân hàng Việt Nam đều phải qua bước sàng lọc rủi ro môi trường trước khi giải ngân."
  ],
  "pitfalls": [
    "Nộp hồ sơ xin Tín dụng xanh nhưng chỉ nói chung chung 'dự án thân thiện môi trường' mà không có số liệu định lượng (giảm bao nhiêu kWh điện, bao nhiêu tấn CO2, tiết kiệm bao nhiêu m3 nước).",
    "Thiếu Giấy phép môi trường hoặc Đăng ký môi trường theo Luật BVMT 2020 khiến ngân hàng bị vướng quy định Thông tư 17/2022/TT-NHNN không thể giải ngân.",
    "Đặt mục tiêu bền vững (SPTs) quá dễ đạt (Business-as-usual) khiến bộ phận ESG của ngân hàng từ chối công nhận là khoản vay bền vững."
  ],
  "checklist": [
    "Bản Thuyết minh Dự án Tín dụng xanh (Green Project Brief) định lượng tác động môi trường",
    "Bảng thiết kế chỉ số KPI và Mục tiêu bền vững (SPTs) cho khoản vay SLL",
    "Checklist hồ sơ môi trường bắt buộc theo Thông tư 17/2022/TT-NHNN",
    "Mẫu Báo cáo sử dụng vốn và tác động môi trường gửi ngân hàng hàng năm"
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
