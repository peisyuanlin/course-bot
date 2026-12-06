"""
課程小助教：讀 LLM Wiki 回答問題的聊天機器人

  GET  /      → 回傳聊天網頁（templates/index.html）
  POST /chat  → 收 {"message", "history"}，回 {"reply", "sources"}

/chat 照 LLM Wiki 的查詢流程，呼叫 Gemini 兩次：
  1. 讀 wiki/index.md（目錄），請 LLM 挑出相關頁面
  2. 程式讀出那幾頁
  3. 把頁面和問題交給 LLM，請它根據頁面回答

本機執行：python app.py            （打開 http://localhost:5000）
Render 上：gunicorn app:app
"""
import os
import re
from pathlib import Path

from flask import Flask, jsonify, render_template, request
from google import genai
from google.genai import errors, types

app = Flask(__name__)

# ---------- 設定：金鑰和模型都從環境變數讀，不寫死在程式裡 ----------
API_KEY = os.environ.get("GEMINI_API_KEY")
MODEL = os.environ.get("GEMINI_MODEL", "gemini-3.5-flash-lite")
MAX_PAGES = 3  # 每題最多讀幾頁

client = genai.Client(api_key=API_KEY) if API_KEY else None

# ---------- 伺服器啟動時，先讀好 wiki 的目錄 ----------
WIKI_DIR = Path(__file__).parent / "wiki"
INDEX_TEXT = (WIKI_DIR / "index.md").read_text(encoding="utf-8")

# 目錄裡每一行長這樣：- [[rag]]：RAG 如何透過向量檢索…
# 只有目錄裡出現、而且檔案真的存在的頁面，才可以被讀取
PAGES = {}  # 檔名 → 頁面標題
for name in re.findall(r"\[\[([^\]]+)\]\]", INDEX_TEXT):
    path = WIKI_DIR / f"{name}.md"
    if path.exists():
        first_line = path.read_text(encoding="utf-8").splitlines()[0]
        PAGES[name] = first_line.lstrip("# ").strip()

PICK_PROMPT = f"""你是課程知識庫的導覽員。下面是知識庫的目錄，每一行是一個頁面：[[檔名]]：這頁回答什麼問題。

{INDEX_TEXT}

請根據使用者的問題（以及前面的對話），挑出最可能有答案的頁面，最多 {MAX_PAGES} 頁。
只輸出檔名，一行一個，不要加任何說明。如果沒有任何相關頁面，只輸出 NONE。"""

ANSWER_PROMPT = """你是這門生成式 AI 課程的小助教，只能根據提供的 wiki 頁面回答。
規則：
1. 用繁體中文，口氣親切、簡潔，用純文字回答，不要用 Markdown 符號。
2. 只能使用提供的頁面內容，不要自己補充頁面沒有的知識。
3. 如果頁面裡找不到答案，就說「這個問題知識庫裡沒有資料」，並建議可以去問老師或助教。
4. 使用者只是打招呼或閒聊時，簡短回應，並邀請他問課程相關的問題。"""


def to_contents(history, last_text):
    """把前端送來的對話紀錄，轉成 Gemini 要的格式（只帶最近 6 則）。"""
    contents = [
        types.Content(role=h["role"], parts=[types.Part(text=h["text"])])
        for h in history[-6:]
        if h.get("role") in ("user", "model") and h.get("text")
    ]
    contents.append(types.Content(role="user", parts=[types.Part(text=last_text)]))
    return contents


def ask_llm(system_prompt, contents):
    resp = client.models.generate_content(
        model=MODEL,
        contents=contents,
        config=types.GenerateContentConfig(system_instruction=system_prompt),
    )
    return resp.text or ""


def pick_pages(message, history):
    """第 1 步：給 LLM 看目錄，請它挑頁面。只接受目錄裡真的有的檔名。"""
    reply = ask_llm(PICK_PROMPT, to_contents(history, message))
    found = []
    for name in PAGES:
        m = re.search(rf"(?<![\w-]){re.escape(name)}(?![\w-])", reply)
        if m:
            found.append((m.start(), name))
    return [name for _, name in sorted(found)][:MAX_PAGES]


@app.get("/")
def home():
    return render_template("index.html")


@app.post("/chat")
def chat():
    data = request.get_json(silent=True) or {}
    message = (data.get("message") or "").strip()
    history = data.get("history") or []

    if not message:
        return jsonify({"error": "訊息是空的"}), 400
    if client is None:
        return jsonify({"error": "伺服器沒有設定 GEMINI_API_KEY"}), 500

    try:
        # 第 1 步：讀目錄，請 LLM 挑頁面
        names = pick_pages(message, history)

        # 第 2 步：程式讀出那幾頁的內容
        pages_text = "\n\n".join(
            f"===== 頁面：{n} =====\n{(WIKI_DIR / f'{n}.md').read_text(encoding='utf-8')}"
            for n in names
        ) or "（沒有找到相關頁面）"

        # 第 3 步：把頁面和問題交給 LLM 回答
        question = f"參考頁面：\n{pages_text}\n\n使用者的問題：{message}"
        reply = ask_llm(ANSWER_PROMPT, to_contents(history, question))

        sources = [{"name": n, "title": PAGES[n]} for n in names]
        return jsonify({"reply": reply.strip(), "sources": sources})

    except errors.APIError as e:
        app.logger.exception("Gemini 呼叫失敗")
        if e.code == 429:
            return jsonify({"error": "Gemini 的免費額度暫時用完了，請稍後再試"}), 429
        return jsonify({"error": f"呼叫 Gemini 失敗（{e.code}）：{e.message}"}), 502
    except Exception as e:
        app.logger.exception("伺服器錯誤")
        return jsonify({"error": f"伺服器錯誤：{e}"}), 500


if __name__ == "__main__":
    # 只在自己電腦測試用；上線交給 gunicorn
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=True)
