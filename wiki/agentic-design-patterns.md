# Agentic Design Patterns（代理設計模式）

## 重點摘要
- 吳恩達提出四大 Agentic Design Patterns：Reflection、Tool Use、Planning 與 Multiagent Collaboration。
- Reflection 讓作者與評論員 LLM 反覆審修初稿以提升品質。
- Tool Use 透過兩階段呼叫外部函式並傳回 JSON 資料，補足計算與即時查詢短板。
- MCP 標準化單一 Agent 與工具互動，A2A 則規範多代理之間協作。

## 內容
吳恩達（Andrew Ng，2024）歸納出四種 AI Agent 設計模式：

1. **Reflection（反思）**：由第一個 LLM（作者）寫初稿，交給第二個 LLM（評論員，可用不同模型）提出改善建議，再由作者改寫並反覆迭代。
2. **Tool Use（工具使用）**：將精確計算、即時庫存或搜尋等 LLM 弱項交給函式工具。分兩階段執行：先提供函式說明（如 `get_menu`、`quote_order`），由 LLM 決定呼叫參數；執行函式並回傳電腦偏好的 **JSON 格式**結果後，再請 LLM 據此回答使用者。
3. **Planning（規劃）**：讓模型先「想一想、打草稿」再回答，代表方法是 **CoT（Chain-of-Thought）**，能系統拆解問題與排序優先順序（如 DeepSeek-R1 用 `<think>` 與 `</think>` 包住思考）。特定任務自行設計思考步驟往往更有效。
4. **Multiagent Collaboration（多代理合作）**：多個 Agent 分工合作，常設一位 PM 角色的 LLM 拆解並指派任務。

跨系統標準方面，Anthropic 的 **MCP（Model Context Protocol）** 標準化單一 Agent 使用外部工具與資料來源的方式；Google 的 **A2A（Agent-to-Agent）** 則定義代理之間的資訊交換與協調規範。

## 來源
- `08教AI做事的方法.pdf`（第 17–38 頁）

## 相關頁面
- [[ai-agent-and-harness]]
- [[responsible-ai]]
- [[loop-and-graph-engineering]]
- [[agents-md-and-coding-agents]]
