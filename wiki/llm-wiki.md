# Karpathy 的 LLM Wiki 方法

## 重點摘要
- Andrej Karpathy 於 2026 年 4 月提出用 LLM 替自己編譯並維護個人化的 Markdown 維基知識庫。
- 核心架構包含只讀的 `raw/` 原始資料、由 AI 編寫串連的 `wiki/` 頁面，以及總目錄 `index.md`。
- 在數十萬字的中小規模下，LLM 依靠 `index.md` 即可直接查找與研究，不一定要動用複雜 RAG。
- 教材實作強調「先讓 AI 訪談釐清需求、確認摘要後再生成 `AGENTS.md`」，而非一句話直接建立。

## 內容
2026 年 4 月 Andrej Karpathy 發表關於 LLM Wiki 的構想（例如 Farzapedia 個人化維基），主張將大量 LLM token 用於整理與累積知識，而非每次重新從零搜尋。核心原則是「人類幾乎不手動編輯維基，由 LLM 全權撰寫與維護」。

其工作架構分為三個核心部分：**Data Ingest（資料匯入）**將文章、論文、程式碼、圖片等放入 `raw/` 目錄，再由 LLM 逐步「編譯」成 `wiki/` 裡一系列附帶摘要、概念條目與雙向連結的 `.md` 檔案；**IDE 前端**使用 Obsidian 檢視原始資料、wiki 與視覺化內容（如 Marp 投影片或 matplotlib 圖表）；**Q&A 與輸出歸檔**則是當知識庫累積到一定規模（如約 100 篇文章、40 萬字）時，Agent 直接依賴 `index.md` 與簡短摘要就能找到關鍵頁面回答複雜問題，並把問答報告或圖表重新歸檔回 wiki。此外還會執行 **Linting（健檢）**檢查矛盾、補齊缺漏與發掘新連結，甚至用 Vibe Coding 撰寫 CLI 搜尋工具協助查詢。

課程第 10 單元特別示範建置 LLM Wiki 的正確流程：先執行 `git init` 並把資料放進 `raw/`，開場要求 AI「先不要建任何檔案，一次問一題、共 8–10 題來釐清需求」（至少涵蓋讀者、頁面類型、語言、出處細度、矛盾處理、匯入節奏、後續產出與 lint 項目），確認需求摘要後才生成 `AGENTS.md`，最後分批 ingest 並 commit 紀錄進度。

## 來源
- `07讓AI看懂你的世界.pdf`（第 35–48 頁）
- `09換你當老闆.pdf`（第 32–35 頁）
- `10把你的工作拆成AI能做的流程.pdf`（第 28–36 頁）

## 相關頁面
- [[rag]]
- [[agents-md-and-coding-agents]]
- [[ai-agent-and-harness]]
- [[loop-and-graph-engineering]]
