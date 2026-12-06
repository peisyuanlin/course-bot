# 多模態聊天機器人與 VQ-VAE／VQ-GAN 生圖原理

## 重點摘要
- 現代多模態 LLM 透過 Early Fusion 把圖像與文字都轉成 Token，用同一套 Transformer 處理。
- VQ-VAE 讓潛在向量只能從有限個固定碼表中挑選編號，成功把連續圖片離散化為 Token 序列。
- 搭配 VQ-GAN（加入生成器與鑑別器）可大幅提升圖片還原畫質。
- 統一風格的創作工作流可透過先寫內容筆記、轉一頁式網頁再產出圖卡的 Skills 流程自動化。

## 內容
現代對話機器人（如 ChatGPT）已能直接在對話中將照片轉成吉卜力風格、3D 卡通化、製作微縮模型甚至輸出固定角色設定圖。這背後與單純串接獨立擴散模型不同的一種整合方式，稱為 **Early Fusion**：把圖像當成另一種「語言」，將圖像 token 與文字 token 一起送進同一個 Transformer 的 Embedding 層，讓模型像「預測下一個文字」一樣去預測「下一個圖像 token」。

要做到這點，關鍵在於幫圖片打造一個 **Tokenizer**，代表方法即為 **VQ-VAE**（Vector Quantized VAE，一種特殊的 VAE）。與傳統 VAE 允許潛在向量取任意連續實數不同，VQ-VAE 規定潛在空間只有有限個固定向量選擇 $\{e_1, e_2, \dots, e_K\}$（碼表）。當一張圖片切成小塊送進 Encoder 後，每一塊都會對齊並挑出最接近的碼表編號，整張圖因此被轉換成一連串整數索引（例如 `37, 5, 76, 12, ...`），成功交給 Transformer 接龍生成；為了進一步提升重建畫質，還會結合 **VQ-GAN** 引入生成器與鑑別器對抗訓練（完整訓練目標式細節教材未展開）。

在實務創作上，課程第 12 單元亦示範如何打造「統一風格圖像產生 Agent」（例如日系手帳、手繪塗鴉或四格漫畫風教學圖卡）：先明確拆解人類工作步驟，分別封裝成生成介紹筆記（`notes`）、生成無插圖一頁式網頁（`html`）與生成視覺圖卡（`png`）的 Skills，讓 AI 穩定產出風格一致的系列作品。

## 來源
- `12為什麼聊天機器人也會畫圖.pdf`（第 3–25 頁）

## 相關頁面
- [[tokenizer-and-bpe]]
- [[next-token-prediction]]
- [[autoencoder-and-vae]]
- [[gan-and-variants]]
- [[diffusion-models]]
- [[ai-agent-and-harness]]
