# HarvestIQ - Design Document - Release 1.0
Date: 17 December
First Slice only. No total is final.

## 1. Approved Rules
- Onion only. Lasalgaon for all purchases, Pimpalgaon only for sales made there.
- Bag = 50 kg, except Gonya in Deola centre = 45 kg. Buy point = MARKET column.
- RATE < 100 is per kg, multiply by 100 per row to get Rs per quintal.
- A and B grades kept as in file. Do not merge.
- A and B grades each compared with Lasalgaon maximum on sale day, not modal price. Maximum used only for Direct (export) check. No grade compared with modal price alone.
- Direct (export) comparison vs Lasalgaon maximum on sale day, exporter sales checked against A grade only.
- Blank fields left blank and listed. Rabi purchases April to June blank chawl = unassigned chawl, split across chawls in proportion, not dropped.
- No member code: matched by mobile number only where present, listed otherwise. No matching by name.
- Rain damage lots not counted as underpaying.
- Shree Om Traders and Shri Om Traders treated as one buyer.
- Public prices: Agmarknet only. No public data edited. Missing days left blank and listed. No prices beyond months in files.

## 2. Tables
- Purchases, Sales, Members, Chawls, Market Prices (Agmarknet), Checks, Measures
- Each row linked by date, member, grade, chawl, market.

## 3. Row Accounting
- Dec 2025: 252 rows = 244 kept + 8 set aside (6 exact duplicate extra + 2 Demo)
- Mar 2026: 427 rows = 421 kept + 6 set aside (3 exact duplicate extra + 3 TEST/Demo)
- Total: 679 rows = 665 kept + 14 set aside
- Duplicates and TEST/Demo rows listed separately, not deleted.

## 4. Checks
- Every row accounted for. Blank fields listed. Duplicate check. TEST/Demo check. Rate conversion check per row. Bag weight check. Grade check. Member code check.

## 5. Measures
- Price vs Lasalgaon maximum. Underpaying check excluding rain damage. Direct export check vs A grade.

## 6. Public Data
- Source: Agmarknet, Lasalgaon prices only. Missing days blank and listed separately.

## 7. Risks
- Missing public days, blank fields, duplicate rows, grade mixing, wrong bag weight.

## 8. Decision Log
- Every assumption where rules do not cover a case is recorded here.
- Assumption 1: Rates below 100 treated as per kg.
- Assumption 2: Gonya Deola 45 kg tied to MARKET column.
- Assumption 3: Rabi unassigned chawl split in proportion.
- Assumption 4: Shree Om / Shri Om as one buyer.
- Assumption 5: If sale day has no Lasalgaon price, no comparison made, left blank.
- Assumption 6: Advance payment not treated as sale price.
- Assumption 7 / Open Point: Week 2 start date and scope are an open point as of 17 Dec. Waiting for Swati Madam's written confirmation before starting Week 2 - Load and Validate Files. No Week 2 work started.

## 9. Charts 1 to 8
- Charts to be added in First Slice only after approval of next stage. No total is final.
