# Diffusion Models 與 Stable Diffusion（LDM）

## 重點摘要
- Diffusion Models 可視為「Encoder 靠公式計算、只訓練 Decoder 去雜訊」的特殊 Autoencoder。
- 模型不直接預測複雜原圖，而是用 U-Net 預測雜訊 $\varepsilon_\theta$ 並反覆減去還原圖像。
- Stable Diffusion（LDM）先用 VAE 把圖像縮小壓進潛在空間，再做擴散與 CLIP 文字引導。

## 內容
擴散模型（Diffusion Models）源自 2015 年非平衡熱力學研究，並於 2021 年 OpenAI 論文正式擊敗 GAN，成為 Midjourney、Flux.2 Pro、Qwen Image 2.1 與 Z-Image-turbo 等文生圖核心。

課程將其比擬為特殊 Autoencoder：**Encoder 不必訓練，而是用數學逐步加入高斯雜訊**（$\beta_1 < \dots < \beta_T$，$\alpha_t = 1-\beta_t$），並可用 $\bar{\alpha}_t = \prod_{i=1}^t \alpha_i$ 一次算出 $x_t = \sqrt{\bar{\alpha}_t}x_0 + \sqrt{1-\bar{\alpha}_t}\varepsilon$。反向生成時，因直接從純雜訊推回原圖太難，Decoder 神經網路改學「預測雜訊 $\varepsilon_\theta$」，再將隨機雜訊反覆減去預測雜訊即可生圖。

2022 年的 **Latent Diffusion Models（LDM）** 即 **Stable Diffusion**，它先訓練 VAE 將 $512\times 512$ 圖像壓縮八倍成 $64\times 64$ 潛張量（缺 VAE 無法運作，可替換預設、EMA 或 MSE 版本），再用 U-Net 與 Scheduler 反覆去噪 $N$ 次，最後由 VAE Decoder 還原大圖。文字生圖則是透過 CLIP 文字 Transformer 把 prompt 轉成向量（$77\times 768$）當作 $K, V$，與潛張量來的 $Q$ 做 Cross-Attention 融合，並可調整 `Weight` 與 `Stop At`。

## 來源
- `05AI怎麼記得前面說過什麼？.pdf`（第 67 頁）
- `11從VAE開始的冒險旅程.pdf`（第 34–72 頁）

## 相關頁面
- [[generative-latent-space]]
- [[autoencoder-and-vae]]
- [[gan-and-variants]]
- [[transformer-and-attention]]
- [[multimodal-llm-and-vqvae]]
