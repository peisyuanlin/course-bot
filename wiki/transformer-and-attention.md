# Transformer 與 Self-Attention 注意力機制

## 重點摘要
- Google 於 2017 年提出 Transformer，透過平行計算一次生成各時間點記憶以取代 RNN。
- 每個輸入字透過線性轉換生成 Query（$Q$）、Key（$K$）、Value（$V$）三個特徵向量。
- Self-Attention 以內積計算 $Q$ 與 $K^T$ 關聯度，除以 $\sqrt{d_k}$ 經 Softmax 後加權合成 $V$。
- Multi-Head 與 Decoder Masked 機制讓模型捕捉多重關聯且避免偷看未來文字。

## 內容
2017 年 Google 發表《Attention is All You Need》，提出 Transformer 以取代無法平行運算的 RNN，目標一次同時算出所有位置記憶 $h_1, \dots, h_T$。推導以列向量為主體：矩陣乘法先列後行、以內積衡量相似度，並將矩陣乘法視為列向量的線性組合。

核心為 QKV 注意力機制：輸入序列矩陣 $X$（詞向量）分別乘上學得的矩陣 $W_Q, W_K, W_V$，一次算出 $Q=XW_Q$、$K=XW_K$ 與 $V=XW_V$。計算時將 $q_i$ 與各 $k_j$ 做內積衡量關聯強度，經 Softmax 算出權重 $\alpha_j$ 後對 $v_j$ 加權平均即得 $h_i = \sum \alpha_j v_j$。因 Softmax 會贏者通吃，需除以 $\sqrt{d_k}$（Key 維度平方根或適當縮放超參數）把數值拉回 0 附近：
$$\text{Attention}(Q, K, V) = \text{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V$$

Multi-Head Attention 透過多組不同的 $W_Q^n, W_K^n, W_V^n$ 捕捉多元關聯。在原架構中，Encoder 使用 Self-Attention（$Q,K,V$ 皆源自自身輸入）；Decoder 第一層為 Masked Multi-Head Self-Attention，會遮蔽尚未生成的未來輸入，中間層則以自身前層輸出為 $Q$、來自 Encoder 的 $K, V$ 進行交互注意力運算。

## 來源
- `04LLM只是在猜下一個字？.pdf`（第 27–31 頁）
- `05AI怎麼記得前面說過什麼？.pdf`（第 10–40 頁）

## 相關頁面
- [[neural-network-basics]]
- [[rnn]]
- [[loss-function-and-softmax]]
- [[positional-encoding-and-stability]]
- [[next-token-prediction]]
