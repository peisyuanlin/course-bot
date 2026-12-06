# 課程小助教

一個讀 LLM Wiki 回答問題的聊天機器人。知識來自 `wiki/`：課程教材整理成的 31 頁 wiki（規則見 `AGENTS.md`）。

## 運作方式

| 檔案 | 角色 |
|---|---|
| `templates/index.html` | 前端：HTML、CSS、JavaScript 都在這 |
| `app.py` | 後端（Flask）：`GET /` 回網頁、`POST /chat` 回答問題 |
| `wiki/` | 知識庫，`wiki/index.md` 是目錄 |
| `requirements.txt` | 要安裝的套件 |

`POST /chat` 照 LLM Wiki 的查詢流程，每題呼叫 Gemini 兩次：

1. 把 `wiki/index.md`（目錄）和問題交給 Gemini，請它挑出最相關的頁面（最多 3 頁）
2. 程式讀出那幾頁（只接受目錄裡真的有的檔名）
3. 把頁面和問題交給 Gemini，請它只根據頁面回答
4. 回傳答案，以及參考了哪幾頁

## 本機執行

```bash
pip install -r requirements.txt

# macOS / Linux
export GEMINI_API_KEY="你的金鑰"
export GEMINI_MODEL="gemini-3.5-flash-lite"   # 可省略，這是預設值

# Windows PowerShell
$env:GEMINI_API_KEY="你的金鑰"

python app.py   # 打開 http://localhost:5000
```

金鑰在 Google AI Studio → Get API key 申請。免費方案能用哪些模型，到 AI Studio 的 rate limit 頁面確認，再用 `GEMINI_MODEL` 換。

## 部署到 Render

New → Web Service → 連 GitHub、選這個 repo，Language 選 Python：

- Build Command：`pip install -r requirements.txt`
- Start Command：`gunicorn app:app`
- Environment：`GEMINI_API_KEY`（必填）、`GEMINI_MODEL`（選填）

之後每次 `git push`，Render 會自動重新部署。

## 更新知識庫

1. 新教材放進 `raw/`（`raw/` 不會推上 GitHub，教材 PDF 太大，機器人也用不到）
2. 請 AI agent 先讀 `AGENTS.md`，照規則更新 `wiki/` 和 `wiki/index.md`
3. `git push`，Render 自動重新部署，機器人就學到新內容
