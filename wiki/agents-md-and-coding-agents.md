# AGENTS.md 規則手冊與 Coding Agent

## 重點摘要
- Coding Agent（Antigravity、Claude Code、Codex、OpenCode）重視檢視 diff、git 版控與腳本測試。
- 工程兩大習慣：用 `git` 保留回退點，以及「做完了不是 AI 說了算，而是腳本說了算」。
- 規則手冊跨工具互通：`AGENTS.md` 通用，`CLAUDE.md` 可寫 `@AGENTS.md` 共用，且只維護一份。

## 內容
代理工具可分為 Work Agent（如 ChatGPT Work、Claude、OpenWorker）與 **Coding Agent**（如 Antigravity、Claude Code、Codex、OpenCode）。兩者都以專案資料夾、手冊與 Skills 為核心，但 Coding Agent 預設能看見每一行修改（diff），並以 `git` 版本控制作為基本盤，讓每一步都可回退；在驗收上更強調「可執行的檢查」，因為只說「檢查一下」不算驗證，必須由測試或檢查腳本說了算。

為避免對話越長越亂或換電腦遺失脈絡，應在專案根目錄撰寫「員工手冊」（先與 AI 討論需求摘要再生成）。各家對檔名支援不同：`AGENTS.md` 屬於通用格式（Antigravity、OpenCode 等皆讀得懂）；Claude Code 讀 `CLAUDE.md`；Gemini 系列支援 `GEMINI.md`。

撰寫手冊有三大提醒：（1）**別寫太長**，Antigravity 規則檔上限為 12,000 字元，過細流程應拆到 `SKILL.md`；（2）**只維護一份**，因 `GEMINI.md` 優先序高於 `AGENTS.md`，兩份並存容易打架；（3）**用引用共用**，Claude Code 使用者在 `CLAUDE.md` 寫一行 `@AGENTS.md` 即可共用，換工具免重寫。

## 來源
- `09換你當老闆.pdf`（第 15–24 頁）
- `10把你的工作拆成AI能做的流程.pdf`（第 8–15、33–34 頁）

## 相關頁面
- [[ai-agent-and-harness]]
- [[llm-wiki]]
- [[loop-and-graph-engineering]]
- [[vibe-coding]]
