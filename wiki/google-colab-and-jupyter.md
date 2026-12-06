# Google Colab 與 Jupyter 實作技巧

## 重點摘要
- Google Colab 是雲端版 Jupyter Notebook，用 Google 帳號即可免費使用 GPU 或 TPU。
- 可直接載入 GitHub（如 `yenlung`）上的筆記本並另存副本到雲端硬碟。
- 善用魔術指令（`%matplotlib inline`）、快捷鍵（`Shift+Enter`、`Shift+Tab`、`Tab`）與 Markdown。
- 使用 `ipywidgets` 的 `interact`，替函式加上參數即可自動產生互動介面。

## 內容
Google Colab 是雲端版 Jupyter Notebook（前身為 Fernando Pérez 開發的 IPython Notebook，支援 Python、Julia、R），免安裝即可在「編輯 > 筆記本設定」啟用免費 GPU 或 TPU。課程程式可從 GitHub 分頁輸入 `yenlung` 載入，再於雲端硬碟儲存副本。設定上建議關閉干擾的自動完成、將縮排設為 4，或開啟療癒的柯基犬、貓咪與螃蟹模式；執行儲存格按 `Shift + Enter`。

常用功能包含以 `%` 開頭的魔術指令，標準起手式為 `%matplotlib inline` 搭配 `numpy`、`pandas` 與 `matplotlib.pyplot`，另有 `%cd`、`%save`、`%run`、`%timeit`，以及 `!` 系統指令（如 `!pwd`）。查詢說明可用 `?` 或 `Shift + Tab`；`Tab` 鍵可補完指令或用 `\pi` + `Tab` 輸入希臘字母變數。繪圖常用 `plt.plot(X, Y)` 並可用 `zip`／`zip(*points)` 互換座標格式。按 `Ctrl+M` 再按 `M` 可切為 Markdown 筆記模式（`Y` 切回 Code），支援標題、條列、圖片與 LaTeX 數學式。若要互動實驗，可匯入 `from ipywidgets import interact`，將帶預設值的函式傳入即可自動生成滑桿或下拉選單。

## 來源
- `01如何不焦慮地學AI.pdf`（第 56–108 頁）

## 相關頁面
- [[neural-network-basics]]
- [[system-prompt-and-aisuite]]
- [[github-pages-deployment]]
