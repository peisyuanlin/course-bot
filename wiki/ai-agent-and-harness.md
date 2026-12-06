# AI Agent 與 Harness 工作裝備

## 重點摘要
- 課程定義 `AI Agent = AI Model + Harness`，即「教 AI 用我們做事的方法做事情」。
- 代理式（Agentic）工作流將互動從「問答取文字」轉變為把任務「交辦給 AI 產出成品」。
- Model 負責思考，Harness（工作裝備）負責執行讀寫檔、終端機與外部工具。
- 交辦任務須講清三件事：要什麼成品、有什麼限制、怎麼算做完。

## 內容
單次 Prompt 如同逼人寫文章不准按刪除鍵；人類工作會查資料、用計算機、試錯與修改。課程將 LLM 時代的代理人定義為 **`AI Agent = AI Model + Harness`**（呼應 Russell & Norvig 感知並行動的定義），例如用 RAG 自動找資料即屬於 AI Agent。這讓使用者從對話式（Chat，自己當搬運工）進化到代理式（Agentic，把整件工作交辦給像同事的 AI 自行完成多步驟流程）。

其中 AI Model 是負責思考規劃的「大腦」，**Harness（工作裝備）** 才是真正能動手並回報結果的關鍵。完整 Harness 包含六大元件：工作環境（沙盒電腦）、工具（讀寫檔、終端機、瀏覽器、搜尋）、連接器（MCP 串接 Gmail／雲端硬碟等）、技能（含 `SKILL.md` 的標準作業流程）、規則檔（`CLAUDE.md`/`AGENTS.md`）與排程。各家基礎模型差異不大，決定體驗好壞的是 Harness。

當老闆交辦任務給專案型工具（如 ChatGPT Work、Claude、OpenWorker 等）時，核心原則是「不要讓 AI 猜」，必須說清三件事：要什麼成品（位置與格式）、有什麼限制（不可動哪些檔案）、怎麼算做完（驗收方式）。

## 來源
- `08教AI做事的方法.pdf`（第 3–16 頁）
- `09換你當老闆.pdf`（第 3–24 頁）

## 相關頁面
- [[ai-learning-mindset]]
- [[agentic-design-patterns]]
- [[agents-md-and-coding-agents]]
- [[loop-and-graph-engineering]]
- [[rag]]
