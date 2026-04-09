# DAT.co 指標網站作業報告

## 1. Selected Indicator

- **指標名稱**：MicroStrategy (MSTR) Premium to NAV（估算版）
- **選擇原因**：
  1. MSTR 是最具代表性的 DAT.co（持有大量 BTC 的上市公司）。
  2. Premium to NAV 可直接反映市場願意給這類公司「高於資產淨值」多少溢價。
  3. 與 BTC 價格及市場風險偏好有高關聯，具交易與研究價值。

- **計算方式**：
  - `NAV per share = (BTC_price × BTC_holdings) / shares_outstanding`
  - `Premium to NAV (%) = ((MSTR_close / NAV_per_share) - 1) × 100`

> 註：本專案採用固定持幣量與股數快照做估算，因此屬於「估算版」Premium。

## 2. Relationship with Bitcoin (BTC)

- 當 BTC 上漲、風險偏好升高時，市場常提高對 DAT.co 的溢價，Premium to NAV 可能擴大。
- 當 BTC 波動加劇或市場轉避險時，Premium 可能收斂，甚至轉為折價。
- 因此 Premium to NAV 可視為：
  1. 市場對「企業化持幣」的情緒指標。
  2. BTC 現貨之外的槓桿/治理/融資能力定價訊號。

## 3. Data Collection

- **MSTR 日收盤價**：Yahoo Finance chart API
- **BTC 日價格**：Yahoo Finance chart API
- **DAT.co 持幣參考**：BitcoinTreasuries（手動快照）

資料流程：
1. 下載 MSTR 與 BTC 日資料。
2. 以日期對齊。
3. 計算 NAV per share 與 Premium to NAV。
4. 匯出 `data/indicator.json` 給前端圖表讀取。

## 4. Website Visualization

網站功能：
1. 顯示 Premium to NAV 日線圖（全期間）。
2. 顯示最新值、最近 30 日平均與資料筆數。
3. 顯示資料來源與假設參數。

## 5. Deployed Website URL

- **URL**：https://datco-indicator-dashboard-gules.vercel.app

## 6. Discussion / Insights

- 若 Premium 長期高檔，可能代表市場對 DAT.co 模式有成長溢價預期。
- 若 Premium 快速壓縮，可能反映 BTC 波動上升、融資環境收緊，或公司特有風險升高。
- 可進一步加入：
  1. 不同 DAT.co（如 MARA、RIOT）橫向比較。
  2. 事件標記（發債、增發、加倉 BTC）以解釋指標跳動。

## 7. Optional Bonus (AI Summary)

本版本先完成核心需求。若要加分，可新增 LLM API：
1. 讀取最近 30/90 日 Premium 變化。
2. 產生自動摘要（趨勢、異常、可能原因）。
3. 於網頁顯示「AI Insight」區塊。
