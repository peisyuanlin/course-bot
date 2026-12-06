# Loop Engineering 與 Graph Engineering

## 重點摘要
- Loop Engineering 用「會自己執行的規格」取代人類每輪手動下 Prompt。
- 完整的 Loop 需寫清目標、限制、完成標準、停止條件、觸發時機，並設檢查與剎車上限。
- Graph Engineering 由人預先畫出階段節點與退回路線，限制各關權限並確保「小圈快轉」。

## 內容
當工作需要反覆檢查修正時，**Loop Engineering**（Addy Osmani 2026 年命名；如 Geoffrey Huntley 一行 `Ralph loop`：`while :; do cat PROMPT.md | claude ; done`）主張把規則寫成能自己執行的規格。好的 Loop 必須定義五件事：目標、限制、完成標準、停止條件與觸發時機。驗證分兩層：**程式檢查**（確認連結、頁數與溢出）與 **AI 審查**（開新對話只給成品與來源，不可讓 AI 審自己的作品）；同時要設硬上限（如最多改 3 輪）與「資料不足就停」的剎車，控管遠高於聊天的 token 花費。

**Graph Engineering** 進一步掌控流程控制權：Loop 由 AI 決定下一步且常整份重來；Graph 則是人類預先畫好節點與退回路線（例如「檢索 wiki → 覆蓋率關卡 → 證據卡 → 大綱確認 → 逐頁稿 → 忠實度檢查 → 渲染 HTML」）。每關嚴格規定只能看什麼、不能改什麼（如排版不能改字），錯在哪關就退回哪關，並把各關檔案落地（可寫成 `.agents/workflows/`）。好的 Graph 應讓小圈（鄰近修改）快速運作、大圈（退回起點）極少發生。總結選擇原則：一次性任務用 Prompt；標準明確的重複任務用 Loop；多階段協作才用 Graph。

## 來源
- `10把你的工作拆成AI能做的流程.pdf`（第 4–6、16–27、38–51 頁）

## 相關頁面
- [[ai-agent-and-harness]]
- [[agentic-design-patterns]]
- [[agents-md-and-coding-agents]]
- [[llm-wiki]]
