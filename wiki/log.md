# 工作紀錄（Wiki Log）

## 2026-12-06 初次建置課程知識庫

### 執行的動作
- 建立專案規則檔 `AGENTS.md`、`.gitignore` 與私有 GitHub repository `peisyuanlin/course-bot`。
- 使用 Swift（PDFKit + Vision OCR）擷取 `raw/` 內共 13 份教材 PDF 的文字內容（共 887 頁），未更動任何原始檔案。
- 依使用者確認後的頁面清單，於 `wiki/` 下建立 31 篇知識頁面、編寫 `wiki/index.md`，並進行連結、孤立頁面、字數與格式自我檢查。

### 處理的原始教材（`raw/`）
1. `01如何不焦慮地學AI.pdf`（119 頁）
2. `02神經網路的概念.pdf`（123 頁）
3. `03AI為什麼每次都不一樣？.pdf`（102 頁）
4. `04LLM只是在猜下一個字？.pdf`（115 頁）
5. `05AI怎麼記得前面說過什麼？.pdf`（86 頁）
6. `06打造自己的對話機器人.pdf`（80 頁）
7. `07讓AI看懂你的世界.pdf`（52 頁）
8. `08教AI做事的方法.pdf`（56 頁）
9. `09換你當老闆.pdf`（36 頁）
10. `10把你的工作拆成AI能做的流程.pdf`（53 頁）
11. `11從VAE開始的冒險旅程.pdf`（75 頁）
12. `12為什麼聊天機器人也會畫圖.pdf`（26 頁）
13. `把作品放上GitHub Pages：給新手的上傳指引.pdf`（4 頁）

### 建立的新頁面（共 31 頁）
- AI 基礎與學習心法：`ai-learning-mindset.md`、`function-learning-machine.md`、`neural-network-basics.md`、`loss-function-and-softmax.md`、`gradient-descent.md`、`cross-entropy-and-kl-divergence.md`
- 大型語言模型與文字生成：`next-token-prediction.md`、`rnn.md`、`transformer-and-attention.md`、`positional-encoding-and-stability.md`、`sampling-temperature-topk-topp.md`、`word-embedding-and-word2vec.md`、`tokenizer-and-bpe.md`、`local-llm-and-hardware.md`
- 提示工程、RAG 與知識庫：`prompt-engineering.md`、`system-prompt-and-aisuite.md`、`rag.md`、`llm-wiki.md`、`responsible-ai.md`
- AI Agent 與自動化工作流：`ai-agent-and-harness.md`、`agentic-design-patterns.md`、`vibe-coding.md`、`agents-md-and-coding-agents.md`、`loop-and-graph-engineering.md`
- 圖像生成與多模態：`generative-latent-space.md`、`gan-and-variants.md`、`autoencoder-and-vae.md`、`diffusion-models.md`、`multimodal-llm-and-vqvae.md`
- 課程實作工具：`google-colab-and-jupyter.md`、`github-pages-deployment.md`
