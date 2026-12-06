# RAG（檢索增強生成）

## 重點摘要
- RAG 透過自動檢索正確資訊放進 Prompt，降低 LLM 錯誤與幻覺。
- 核心以 Embedding 模型搭配對比學習（Contrastive Learning）比對問題與文件相似度。
- 文件可採切塊或主動整理並加上 Metadata，檢索後可做 Reranking 與上下文擴展。
- RAG 也能當作 LLM 長期記憶；全文放得下時亦可改用 KV-Cache 的 CAG。

## 內容
RAG（Retrieval-Augmented Generation）本質上就是自動化 Context Engineering：先準備好知識庫，提問時找出最相關片段放入 Prompt 請 LLM 回答。

核心依賴 **Embedding 模型**（通常是語言模型）將文字化為特徵向量，並常透過對比學習（Contrastive Learning）訓練，拉近問題 $q$ 與正確答案 $k^+$、推遠不相關段落 $k^-$（部分模型會區分 `query:` 與 `passage:` 前綴，非通用規範）。建立資料庫時，傳統做法把 `.txt`、`.pdf`、`.docx` 自動切塊（如 500 字一塊、重疊 50 字），較新做法則主動整理結構並加上 **Metadata**（來源、頁碼、標題、日期、分類），支援關鍵字與條件過濾。檢索後可經 **Reranking** 重新排序或補回前後文字與整篇文章，再以 `{retrieved_chunks}` 搭配 `{question}` 送入 Prompt。

此外，系統可同時使用多個向量資料庫。教材將當次對話比作「短期記憶」，把過去對話存進向量資料庫則是「長期記憶」。若資料全部放得下上下文視窗，也能用 **CAG** 以 KV-Cache 預先快取資料鍵值。作業分為建立向量資料庫（RAG 01）與實作問答機器人（RAG 02）。

## 來源
- `07讓AI看懂你的世界.pdf`（第 3–34、50–51 頁）

## 相關頁面
- [[word-embedding-and-word2vec]]
- [[prompt-engineering]]
- [[system-prompt-and-aisuite]]
- [[llm-wiki]]
- [[ai-agent-and-harness]]
