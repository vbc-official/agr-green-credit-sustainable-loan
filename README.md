# Chuẩn bị hồ sơ tiếp cận Tín dụng xanh và khoản vay liên kết bền vững

> **Nhóm chuyên môn:** Nông nghiệp, OCOP, HTX & ESG Xanh | **Kho độc lập:** `vbc-official/agr-green-credit-sustainable-loan` | **Giấy phép:** MIT

Hướng dẫn doanh nghiệp nông nghiệp và Hợp tác xã chuẩn bị hồ sơ kỹ thuật, bộ chỉ số KPI bền vững (SPTs) và báo cáo đánh giá môi trường - xã hội (E&S) để tiếp cận các gói Tín dụng xanh (Green Loan) hoặc Khoản vay liên kết bền vững (SLL) với lãi suất ưu đãi từ ngân hàng.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Chuẩn bị hồ sơ tiếp cận Tín dụng xanh và khoản vay liên kết bền vững** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Doanh nghiệp hoặc HTX muốn vay vốn đầu tư dự án nông nghiệp hữu cơ, hệ thống tưới tiết kiệm nước, điện mặt trời mái nhà, kho lạnh tiết kiệm năng lượng hoặc xử lý chất thải.
- Cần chuẩn bị hồ sơ đáp ứng Khung Tín dụng xanh (Green Loan Principles - GLP) hoặc Khung Khoản vay liên kết bền vững (Sustainability-Linked Loan Principles - SLLP) của ngân hàng thương mại/định chế tài chính (IFC, ADB, BIDV, Vietcombank, ACB...).
- Cần thiết kế các chỉ tiêu mục tiêu bền vững (SPTs) khả thi để được hưởng cơ chế giảm biên độ lãi suất vay.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `agr-green-credit-sustainable-loan` để thực hiện: Chuẩn bị hồ sơ tiếp cận Tín dụng xanh và khoản vay liên kết bền vững."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Chuẩn bị hồ sơ tiếp cận Tín dụng xanh và khoản vay liên kết bền vững."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Chuẩn bị hồ sơ tiếp cận Tín dụng xanh và khoản vay liên kết bền vững."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Thông tư 17/2022/TT-NHNN của Ngân hàng Nhà nước hướng dẫn thực hiện quản lý rủi ro về môi trường trong hoạt động cấp tín dụng của tổ chức tín dụng.
- Quyết định 21/2025/QĐ-TTg (hoặc Danh mục phân loại xanh quốc gia theo Luật BVMT 2020) quy định tiêu chí môi trường và việc xác nhận đối với dự án được cấp tín dụng xanh.
- Bộ nguyên tắc Tín dụng xanh (GLP) và Nguyên tắc Khoản vay liên kết bền vững (SLLP) của Hiệp hội Thị trường Vay vốn (LMA).

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Mục đích & quy mô vốn vay** | Nhu cầu vốn đầu tư (CAPEX/Vốn lưu động), mục đích sử dụng vốn (dự án xanh cụ thể hay vốn chung gắn với cam kết ESG). |
| **Hồ sơ pháp lý & E&S** | Giấy phép môi trường/Đăng ký môi trường, chứng nhận VietGAP/GlobalG.A.P/Organic/ISO 14001 hiện có. |
| **Dữ liệu tài chính & dòng tiền** | Báo cáo tài chính 2-3 năm gần nhất, phương án kinh doanh và nguồn trả nợ dự kiến. |
| **Số liệu tác động môi trường** | Lượng điện/nước tiết kiệm dự kiến, lượng phát thải KNK giảm được hoặc diện tích canh tác bền vững mở rộng. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Mục đích & quy mô vốn vay": "<Nhu cầu vốn đầu tư (CAPEX/Vốn lưu động), mục đíc>",
  "Hồ sơ pháp lý & E&S": "<Giấy phép môi trường/Đăng ký môi trường, chứng n>",
  "Dữ liệu tài chính & dòng tiền": "<Báo cáo tài chính 2-3 năm gần nhất, phương án ki>",
  "Số liệu tác động môi trường": "<Lượng điện/nước tiết kiệm dự kiến, lượng phát th>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Phân biệt và chọn cấu trúc vay: Green Loan vs Sustainability-Linked Loan (SLL)
  - Chọn Green Loan (Tín dụng xanh) nếu khoản vay dùng 100% cho một dự án xanh cụ thể (lắp điện mặt trời, xây nhà máy tái chế phụ phẩm, mở rộng vùng trồng hữu cơ).
  - Chọn Sustainability-Linked Loan (SLL) nếu vay vốn lưu động/mở rộng chung nhưng doanh nghiệp cam kết đạt các chỉ tiêu bền vững (KPIs/SPTs) để được giảm lãi suất (thường giảm 0.1% - 0.5%/năm).

### Bước 2: Đối chiếu dự án với Danh mục Phân loại xanh và quy định Thông tư 17/2022/TT-NHNN
  - Kiểm tra dự án có thuộc các lĩnh vực xanh được ưu tiên (Năng lượng tái tạo, Nông nghiệp bền vững/hữu cơ, Quản lý nước bền vững, Kinh tế tuần hoàn) và không gây hại đáng kể (DNSH) đến các mục tiêu môi trường khác.
  - Hoàn thiện bộ hồ sơ đánh giá rủi ro môi trường (ĐTM/Giấy phép môi trường/Đăng ký môi trường) theo yêu cầu thẩm định bắt buộc của Thông tư 17/2022/TT-NHNN.

### Bước 3: Thiết lập KPI và Mục tiêu hiệu suất bền vững (SPTs) nếu vay SLL
  - Chọn 2-3 chỉ số KPI cốt lõi, đo lường được và có ý nghĩa với ngành (ví dụ: tăng tỷ lệ vùng nguyên liệu đạt GlobalG.A.P từ 30% lên 60%; giảm cường độ phát thải CO2e/tấn sản phẩm 15% trong 3 năm).
  - Xây dựng cơ chế báo cáo tiến độ hàng năm (có thể kèm xác nhận bên thứ ba SPO/Verification nếu khoản vay lớn).

### Bước 4: Lập Đề án sử dụng vốn xanh và Mô hình tài chính trả nợ
  - Soạn Thuyết minh dự án nêu rõ lợi ích kép: hiệu quả tài chính (tăng biên lợi nhuận, tiết kiệm chi phí năng lượng) và lợi ích môi trường - xã hội định lượng.
  - Chuẩn bị tài sản bảo đảm hoặc hợp đồng bao tiêu đầu ra uy tín để tăng điểm xếp hạng tín dụng.

### Bước 5: Nộp hồ sơ ngân hàng và thiết lập quy trình báo cáo phân bổ vốn
  - Làm việc với khối Khách hàng doanh nghiệp / Ban Tín dụng xanh của ngân hàng để thẩm định song song phương án tài chính và tiêu chí xanh.
  - Thiết lập sổ theo dõi giải ngân tách bạch (Ring-fencing) đảm bảo 100% tiền vay Green Loan chi đúng hạng mục xanh đã cam kết.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- 4 Trụ cột của Green Loan (GLP): (1) Sử dụng vốn cho dự án xanh đủ điều kiện; (2) Quy trình đánh giá & chọn lọc dự án; (3) Quản lý dòng tiền giải ngân tách bạch; (4) Báo cáo tác động môi trường định kỳ.
- Cơ chế thưởng/phạt lãi suất của SLL (Margin Ratchet): Nếu đạt đủ các SPTs hàng năm, lãi suất vay giảm `delta` (ví dụ -0.25%/năm); nếu không đạt, lãi suất giữ nguyên hoặc tăng nhẹ theo thỏa thuận.
- Tuân thủ Thông tư 17/2022/TT-NHNN: Mọi dự án đầu tư xin vay vốn tại ngân hàng Việt Nam đều phải qua bước sàng lọc rủi ro môi trường trước khi giải ngân.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Nộp hồ sơ xin Tín dụng xanh nhưng chỉ nói chung chung 'dự án thân thiện môi trường' mà không có số liệu định lượng (giảm bao nhiêu kWh điện, bao nhiêu tấn CO2, tiết kiệm bao nhiêu m3 nước).
- [!] Thiếu Giấy phép môi trường hoặc Đăng ký môi trường theo Luật BVMT 2020 khiến ngân hàng bị vướng quy định Thông tư 17/2022/TT-NHNN không thể giải ngân.
- [!] Đặt mục tiêu bền vững (SPTs) quá dễ đạt (Business-as-usual) khiến bộ phận ESG của ngân hàng từ chối công nhận là khoản vay bền vững.

### Checklist đầu ra bắt buộc
- [ ] Bản Thuyết minh Dự án Tín dụng xanh (Green Project Brief) định lượng tác động môi trường
- [ ] Bảng thiết kế chỉ số KPI và Mục tiêu bền vững (SPTs) cho khoản vay SLL
- [ ] Checklist hồ sơ môi trường bắt buộc theo Thông tư 17/2022/TT-NHNN
- [ ] Mẫu Báo cáo sử dụng vốn và tác động môi trường gửi ngân hàng hàng năm

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/agr-green-credit-sustainable-loan.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\agr-green-credit-sustainable-loan` (Windows) hoặc `~/.gemini/config/plugins/agr-green-credit-sustainable-loan` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/agr-green-credit-sustainable-loan/` vào `.agents/skills/agr-green-credit-sustainable-loan` hoặc `.claude/skills/agr-green-credit-sustainable-loan`.

### Cấu trúc tệp trong Repository
```text
agr-green-credit-sustainable-loan/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/agr-green-credit-sustainable-loan/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
