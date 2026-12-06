# Autoencoder 與變分自編碼器（VAE）

## 重點摘要
- Autoencoder 透過「輸入是什麼、輸出就是什麼」的代理任務，同時學出 Encoder 與 Decoder。
- 交叉組合不同人的 Encoder 與 Decoder，就能做出換臉效果（Deepfake）的基本原型。
- 一般 Autoencoder 的潛在空間如同無規律亂數，隨機取樣無法穩定生成合理圖像。
- VAE 讓網路改學常態分佈的平均值 $\mu$ 與標準差 $\sigma$ 再抽樣，使潛在向量變得可控。

## 內容
在沒有現成「特徵向量標籤」的情況下，**Autoencoder（自編碼器）**採用一個巧妙的代理任務：訓練一個「輸入什麼圖片、輸出就必須還原出同一張圖片」的模型。網路中間刻意縮窄為瓶頸層（Latent Vector），訓練成功後即可一分為二：前半段 **Encoder** 負責將圖片壓縮成能代表特徵的潛在向量（embedding），後半段 **Decoder** 則成為能把向量還原回圖片的生成器。教材也示範，只要各自訓練好人物 A 與人物 B 的自編碼器，把「A 的 Encoder 壓出的向量」送進「B 的 Decoder」，就能將 A 的表情動作套到 B 的臉上，這正是早期 **Deepfake** 的基本原理。

然而，傳統 Autoencoder 並不適合直接用來自由創作。因為它的潛在空間沒有受到約束，兩個在數學距離上很近的隨機向量 $z$，經過 Decoder 解碼後可能毫無關聯，白話說就是 $z$ 如同無法掌控的亂數。

為解決這個缺陷，**VAE（Variational AutoEncoder，變分自編碼器）**不再讓 Encoder 直接輸出固定的潛在向量，而是改為輸出每個維度對應的「平均值 $\mu_i$」與「標準差 $\sigma_i$」，再從這些常態分佈中抽樣生成 latent vector 送給 Decoder 還原（KL 散度等具體損失函數細節教材未展開）。透過強制潛在向量服從常態分佈，隨機生成變得容易掌控。雖然早年 VAE 單獨生圖品質不如 GAN 清晰，但它後來成為 Latent Diffusion 架構中不可或缺的關鍵壓縮元件。

## 來源
- `11從VAE開始的冒險旅程.pdf`（第 18–33 頁）

## 相關頁面
- [[word-embedding-and-word2vec]]
- [[generative-latent-space]]
- [[gan-and-variants]]
- [[diffusion-models]]
- [[multimodal-llm-and-vqvae]]
