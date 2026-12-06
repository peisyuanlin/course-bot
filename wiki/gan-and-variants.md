# GAN 與經典圖像生成演進

## 重點摘要
- 生成對抗網路（GAN）由「生成器」與「鑑別器」相互對抗學習。
- 鑑別器辨識真偽（1 與 0），生成器從隨機 $z$ 學習騙過鑑別器。
- 後續發展出 WGAN、Progressive GAN、StyleGAN（AdaIN）、Pix2Pix 與 CycleGAN。
- GAN 曾為圖像生成巔峰，直到 Diffusion Models 出現才被超越。

## 內容
2014 年 Ian Goodfellow 提出 GAN（LeCun 曾譽為深度學習最具潛力的進展），同時訓練兩個互相對抗的神經網路：**鑑別器 $D$**輸入真實作品標 1、生成作品標 0 以訓練品味；**生成器 $G$**吃進潛在向量 $z \sim p_z$，目標讓 $D(G(z))$ 接近 1 以騙過 $D$，目標函數為：
$$\min_G \max_D V(D, G) = \mathbb{E}_{x\sim p_{\text{data}}}[\log D(x)] + \mathbb{E}_{z\sim p_z}[\log(1 - D(G(z)))]$$
理想終點是生成分佈 $p_g = p_{\text{data}}$，使鑑別器無法分辨。

重要演進包含：**WGAN** 解決原本容易出現 Mode Collapse（只生同一張圖）的問題（數學推導教材未展開）；**Progressive GAN**（2018）從 $4\times 4$ 逐步放大訓練至 $1024\times 1024$ 明星照；**StyleGAN** 把 $z$ 轉成風格向量 $w$，經仿射轉換後透過 **AdaIN**（Adaptive Instance Normalization）在各層持續注入風格提示並加雜訊（如 This Person Does Not Exist）；**Pix2Pix**（2017）做配對影像轉換（衛星圖轉地圖、草圖轉街景），輸入輸出須同送鑑別器；**CycleGAN**（2017）採雙生成器與雙鑑別器實現**免配對**跨領域轉換（如馬變斑馬）。

## 來源
- `03AI為什麼每次都不一樣？.pdf`（第 11–58 頁）

## 相關頁面
- [[generative-latent-space]]
- [[autoencoder-and-vae]]
- [[diffusion-models]]
- [[multimodal-llm-and-vqvae]]
