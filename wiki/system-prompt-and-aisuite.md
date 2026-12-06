# System Prompt 設計與 AISuite 實作

## 重點摘要
- Chat API 訊息包含三種角色：`system`（人設）、`user`（輸入）與 `assistant`（回覆）。
- 設計 `system` prompt 可將通用 LLM 客製為特定風格或功能的對話機器人。
- 吳恩達推出的 AISuite 套件能以統一語法快速切換不同供應商的模型。

## 內容
透過 API 呼叫語言模型時，對話由三種角色（role）構成：`system`（設定 AI 人設、立場與回覆限制）、`user`（使用者輸入）與 `assistant`（模型回覆）。多輪對話實作時，需將過往對話記錄依序放進 `messages` 清單傳入。

課程透過「員瑛式思考產生器（Lucky Vicky）」、股票新聞情意分析、小編助理及只推薦應用數學系的選系諮商師等案例，示範如何以 `system` prompt 客製機器人；撰寫長 prompt 時可先與 AI 討論後輸出成 Markdown，並務必人工檢查修正（例如拿掉不自然的「自曝身分」）。

程式實作採用吳恩達推出的 **AISuite**（`!pip install aisuite[all]` 與 `import aisuite as ai`），特色是安裝簡單且介面統一，只需修改 `model="openai:gpt-4o"` 等名稱即可無縫切換 OpenAI、Groq（提供免費高速開源模型 API）等不同廠商。在 Colab 中可由 `google.colab.userdata` 讀出金鑰寫入 `os.environ`，建立 `client = ai.Client()` 後呼叫 `client.chat.completions.create(model=..., messages=messages)`，並自 `response.choices[0].message.content` 取得回覆。

## 來源
- `06打造自己的對話機器人.pdf`（第 36–48、65–79 頁）

## 相關頁面
- [[prompt-engineering]]
- [[local-llm-and-hardware]]
- [[rag]]
- [[google-colab-and-jupyter]]
