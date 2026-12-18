---
name: str-captable-safe-equity-dilution
description: >-
  Use when: Evaluating competing SAFE or priced-round term sheets before signing. Models founder ownership across post-money SAFEs, convertible notes, valuation caps, discount rates, option pool shuffles, and Series A priced equity rounds. Produces: Pre-round and post-round pro-forma cap table model. | Kích hoạt khi cần: Mô phỏng Cap Table, SAFE, vòng gọi vốn định giá và pha loãng cổ phần - Tính toán tỷ lệ sở hữu của nhà sáng lập qua các vòng gọi vốn SAFE post-money, trái phiếu chuyển đổi, trần định giá, chiết khấu, quỹ ESOP và vòng cổ phần ưu đãi Series A..
---

# Modeling Cap Tables, SAFEs, Priced Rounds, and Option Pool Dilution (Mô phỏng Cap Table, SAFE, vòng gọi vốn định giá và pha loãng cổ phần)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** Startup, SaaS & Business Finance | **Repository:** `vbc-official/str-captable-safe-equity-dilution`
> **VI Summary:** Tính toán tỷ lệ sở hữu của nhà sáng lập qua các vòng gọi vốn SAFE post-money, trái phiếu chuyển đổi, trần định giá, chiết khấu, quỹ ESOP và vòng cổ phần ưu đãi Series A.

## 1. When to Use / Khi nào kích hoạt
- Evaluating competing SAFE or priced-round term sheets before signing.
- Calculating exact founder and early investor dilution across stacked SAFEs with different caps.
- Planning an employee option pool expansion (refresh) as part of a Series A financing.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Distinguish pre-money vs post-money SAFEs (YC standard) because post-money SAFEs dilute founders, not each other.
- Model the option pool increase on a fully diluted post-money basis as investors typically require it pre-money.
- Always compute conversion price as the lower of the Valuation Cap Price and the Discounted Round Price.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Current Cap Table** | Existing common shares, issued options, and unallocated option pool shares. |
| **Outstanding Convertibles** | Principal, valuation cap, discount %, and pre/post-money type for each SAFE or note. |
| **New Round Terms** | Pre-money valuation, new investment amount, and target post-money unallocated option pool %. |
| **Pro-Rata & Liquidation Terms** | Any investor pro-rata rights, accrued note interest, or non-standard preferences. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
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

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- Post-Money SAFE Ownership % = SAFE Investment / Post-Money Valuation Cap.
- Conversion Price = MIN(Valuation Cap / Fully Diluted Pre-Round Shares, Round Price * (1 - Discount Rate)).
- Post-Money Valuation = Pre-Money Valuation + New Investment (including option pool top-up inside Pre-Money).

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
### Common Pitfalls to Avoid
- [!] Stacking multiple post-money SAFEs without realizing they dilute founders cumulatively rather than diluting each other.
- [!] Ignoring the option pool shuffle and overestimating founder post-Series A ownership by 5-8%.
- [!] Confusing pre-money and post-money SAFE mechanics when mixing older and newer YC templates.

### Verification Checklist
- [ ] Pre-round and post-round pro-forma cap table model
- [ ] SAFE and convertible note conversion waterfall schedule
- [ ] Option pool top-up and effective pre-money valuation calculation
- [ ] Founder dilution sensitivity table across valuation scenarios
