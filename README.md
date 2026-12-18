# Modeling Cap Tables, SAFEs, Priced Rounds, and Option Pool Dilution (Mô phỏng Cap Table, SAFE, vòng gọi vốn định giá và pha loãng cổ phần)

> **Category / Danh mục:** Startup, SaaS & Business Finance | **Repository:** `vbc-official/str-captable-safe-equity-dilution` | **License:** MIT

- **EN:** Models founder ownership across post-money SAFEs, convertible notes, valuation caps, discount rates, option pool shuffles, and Series A priced equity rounds.
- **VI:** **Mô phỏng Cap Table, SAFE, vòng gọi vốn định giá và pha loãng cổ phần** - Tính toán tỷ lệ sở hữu của nhà sáng lập qua các vòng gọi vốn SAFE post-money, trái phiếu chuyển đổi, trần định giá, chiết khấu, quỹ ESOP và vòng cổ phần ưu đãi Series A.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Modeling Cap Tables, SAFEs, Priced Rounds, and Option Pool Dilution** (**Mô phỏng Cap Table, SAFE, vòng gọi vốn định giá và pha loãng cổ phần**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Evaluating competing SAFE or priced-round term sheets before signing.
- Calculating exact founder and early investor dilution across stacked SAFEs with different caps.
- Planning an employee option pool expansion (refresh) as part of a Series A financing.

**Sample Prompts (EN / VI):**
- *"Use `str-captable-safe-equity-dilution` to execute Modeling Cap Tables, SAFEs, Priced Rounds, and Option Pool Dilution for my current project."*
- *"Áp dụng skill `str-captable-safe-equity-dilution` (Mô phỏng Cap Table, SAFE, vòng gọi vốn định giá và pha loãng cổ phần) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Modeling Cap Tables, SAFEs, Priced Rounds, and Option Pool Dilution."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Distinguish pre-money vs post-money SAFEs (YC standard) because post-money SAFEs dilute founders, not each other.
- Model the option pool increase on a fully diluted post-money basis as investors typically require it pre-money.
- Always compute conversion price as the lower of the Valuation Cap Price and the Discounted Round Price.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Current Cap Table** | Existing common shares, issued options, and unallocated option pool shares. |
| **Outstanding Convertibles** | Principal, valuation cap, discount %, and pre/post-money type for each SAFE or note. |
| **New Round Terms** | Pre-money valuation, new investment amount, and target post-money unallocated option pool %. |
| **Pro-Rata & Liquidation Terms** | Any investor pro-rata rights, accrued note interest, or non-standard preferences. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Current Cap Table": "<Existing common shares, issued options, and unal>",
  "Outstanding Convertibles": "<Principal, valuation cap, discount %, and pre/po>",
  "New Round Terms": "<Pre-money valuation, new investment amount, and >",
  "Pro-Rata & Liquidation Terms": "<Any investor pro-rata rights, accrued note inter>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Inventory Existing Fully Diluted Shares
  - Sum all issued common shares, exercised options, and granted/unallocated option pool shares.
  - Verify whether any advisor shares or warrants are outstanding and include them in the starting denominator.

### Step 2: Compute Post-Money SAFE Ownership Slices
  - Divide each post-money SAFE amount by its respective post-money valuation cap to determine its exact pre-round ownership %.
  - Sum all post-money SAFE percentages and apply the implied dilution to existing common shareholders.

### Step 3: Calculate Priced-Round Conversion Prices
  - Compute the Cap Price (Valuation Cap / Company Capitalization) and Discount Price (Round Price * (1 - Discount %)).
  - Convert each SAFE/note at the lower of the two prices and track any shadow preferred share overhang.

### Step 4: Solve Option Pool Shuffle Simultaneously
  - Calculate the exact new option pool shares required so the unallocated pool equals the investor's target post-money %.
  - Verify that the option pool increase reduces the effective pre-money price per share paid by the lead investor.

### Step 5: Generate Pro-Forma Cap Table and Sensitivity
  - Produce a clean before-and-after pro-forma cap table showing share counts, price per share, and ownership %.
  - Run a sensitivity table across 3 valuation scenarios so founders see exact dilution impact.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Post-Money SAFE Ownership % = SAFE Investment / Post-Money Valuation Cap.
- Conversion Price = MIN(Valuation Cap / Fully Diluted Pre-Round Shares, Round Price * (1 - Discount Rate)).
- Post-Money Valuation = Pre-Money Valuation + New Investment (including option pool top-up inside Pre-Money).

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Stacking multiple post-money SAFEs without realizing they dilute founders cumulatively rather than diluting each other.
- [!] Ignoring the option pool shuffle and overestimating founder post-Series A ownership by 5-8%.
- [!] Confusing pre-money and post-money SAFE mechanics when mixing older and newer YC templates.

### Verification Checklist
- [ ] Pre-round and post-round pro-forma cap table model
- [ ] SAFE and convertible note conversion waterfall schedule
- [ ] Option pool top-up and effective pre-money valuation calculation
- [ ] Founder dilution sensitivity table across valuation scenarios

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/str-captable-safe-equity-dilution.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\str-captable-safe-equity-dilution` (Windows) or `~/.gemini/config/plugins/str-captable-safe-equity-dilution` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/str-captable-safe-equity-dilution/` into `.agents/skills/str-captable-safe-equity-dilution` or `.claude/skills/str-captable-safe-equity-dilution`.

### Repository Layout / Cấu trúc tệp
```text
str-captable-safe-equity-dilution/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/str-captable-safe-equity-dilution/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
