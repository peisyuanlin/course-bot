# GitHub Pages 新手發佈與排錯指南

## 重點摘要
- 透過 Chrome 或 Edge 即可把 `index.html` 與 `assets/` 上傳到 GitHub 免費發佈為網頁。
- Repository 必須設為 Public，且需將資料夾「裡面的檔案」放進最外層並按 Commit。
- 常見 404、破圖與無法開啟，多因多包一層資料夾、檔名大小寫不同或快取造成。

## 內容
課程提供免安裝軟體的 GitHub Pages 上架步驟，完成後可獲得 `https://你的帳號.github.io/repo名稱/` 網址。

主程式必須叫 `index.html` 並放於資料夾最外層，圖片放進同層 `assets/`；檔名一律使用小寫英文、數字與連字號（如 `lucky-wheel`），避免中文或空格造成網址亂碼。流程為：（1）註冊 GitHub 帳號；（2）建立 **Public** repo（免費帳號只有 Public 可開 Pages，需確認無密碼或 API key），勾選 `Add a README file`；（3）點 `Add file > Upload files`，把資料夾**裡面的** `index.html` 與 `assets/` 拖進網頁並按綠色 `Commit changes`；（4）至 `Settings > Pages`，Source 選 `Deploy from a branch`，Branch 選 `main` 與 `/ (root)` 按 Save，等 1–3 分鐘即完成。

常見排錯：出現 **404** 可能是還在部署，或誤拖外層資料夾導致 `index.html` 不在最外層；本機正常卻**破圖**因 GitHub Pages 區分大小寫而 Windows 不分，應全改小寫；更新仍是**舊版**按 `Cmd/Ctrl + Shift + R` 強制重整；找不到 Pages 選項是因 repo 設為 Private；網頁單檔上傳上限為 25 MB，過大須壓縮圖片。

## 來源
- `05AI怎麼記得前面說過什麼？.pdf`（第 76–85 頁）
- `把作品放上GitHub Pages：給新手的上傳指引.pdf`（第 1–4 頁）

## 相關頁面
- [[vibe-coding]]
- [[google-colab-and-jupyter]]
- [[agents-md-and-coding-agents]]
