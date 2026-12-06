# 本機執行開源 LLM 與硬體記憶體評估

## 重點摘要
- 開源 LLM 依規模分超輕量（4B–12B）、中小型（26B–31B）、中型與超大型（753B 以上）。
- 本機可用 LM Studio（圖形介面）或 Ollama（終端機）執行，確保資料不外傳雲端。
- 4-bit 量化約需「參數量（B）× 0.5 GB」加 1–2 GB VRAM；Mac 統一記憶體可視為 VRAM。
- 算力不足時可用免費高速的 Groq API，或訂閱 Ollama Cloud 跑超大模型。

## 內容
除五大商業模型（OpenAI、Google、Anthropic、xAI、Meta），課程列舉多款開源 LLM：超輕量有 Qwen3.5 4B/9B、K2 Horizon 7B、Gemma4 12B；中小型有 Gemma4 26B/31B、Qwen3.8 27B、Muse Glimmer 30B；中型有 gpt-oss-120B；超大型如 GLM-5.3 753B、MiMo-V2.6-Pro 1000B、Kimi K3 2800B（一般電腦跑不動）。選型可參考 Arena AI 與 Artificial Analysis，並建議自備領域測試 prompt 實測。

本機執行主流工具為 **LM Studio** 與 **Ollama**，最大優點是資料完全留在本地、不外傳。評估硬體時以 4-bit 量化為基準，所需 VRAM 約為「參數量（十億）× 0.5 GB + 1–2 GB」（如 20B 模型建議 16 GB）。NVIDIA GPU 常見 RTX 4090（24 GB）、RTX 5090（32 GB）、H100/H800（80 GB）；Mac 因 Unified Memory 技術，有多少 RAM 幾乎等於多少 VRAM（Mac Studio 最高 512 GB），非 Mac 亦有 128 GB 共用記憶體的 AMD Ryzen AI Max+ 395 與 NVIDIA DGX Spark。此外記憶體頻寬影響速度，同大小下 MoE 模型較快。若硬體不足，可改用採 LPU 加速且免費的 Groq API，或訂閱 Ollama Cloud（如 `ollama pull kimi-k3:cloud`）。

## 來源
- `04LLM只是在猜下一個字？.pdf`（第 85–98 頁）
- `06打造自己的對話機器人.pdf`（第 3–13、70 頁）

## 相關頁面
- [[next-token-prediction]]
- [[responsible-ai]]
- [[system-prompt-and-aisuite]]
