# 提交說明

## AI 工具使用情況

這份作業我有使用 AI 工具（Claude）輔助，主要用在幾個地方：

- **釐清題目需求**：把 docx 題目和 xlsx 測試資料逐欄對應，確認 validation rules 與 API 規格的細節（例如 `notes` 欄位不送 API、duplicate `employee_id` 的判斷順序）。
- **整理實作方向**：討論專案結構要怎麼拆，最後決定 `excel_reader` / `validators` / `api_client` / `importer` 四個檔案，避免一開始就過度拆分。
- **檢查 validation 邊界情境**：針對 salary（`0`、負數、字串、`55000.50`、`50000.0` 這種 Excel 整數浮點）、`join_date`（`2022-02-30` 這種日曆上不存在的日期、`datetime` / `date` 物件）、email（中間有空白、缺 `@`）等情況逐一確認行為。
- **協助驗收測試**：對照 `interview_employee_data.xlsx` 中 `notes` 欄位的預期結果，逐筆檢查 invalid rows 與 valid rows 的判定是否一致；本機 `localhost:8000` 沒有真實 API 時，確認程式仍能完整跑完並把每筆列入 API failed。

實際的程式碼設計、欄位驗證邏輯、輸出格式與測試案例都有我自己審過再決定保留或修改，不是直接照單全收。

## 對話紀錄

完整的 AI 對話紀錄（依題目要求）會於提交時一併附上。
