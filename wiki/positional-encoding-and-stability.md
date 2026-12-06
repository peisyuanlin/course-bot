# 位置編碼與 Transformer 穩定訓練技術

## 重點摘要
- Transformer 平行運算會失去字序資訊，須把 Position Encoding 加進詞向量。
- 原版位置編碼使用不同頻率的 $\sin$ 與 $\cos$ 函數，如轉速快慢不一的時鐘。
- ResNet 殘差連結讓層只需學習「還沒學到的部分」，使 Loss 地形更平順。
- Layer Norm、RMS Norm 到 Dynamic Tanh 皆致力於維持深層網路數值穩定。

## 內容
Transformer 同時對所有字做 Self-Attention 而缺乏先後順序，因此需在詞向量 $x_t$ 上直接加入位置編碼 $p_t$。設計靈感來自進位制：低位數頻率高、高位數週期長。為具備連續、週期性且數值不蓋過原 embedding，原論文設定頻率 $\omega_k = 1 / 10000^{2k/d}$，令偶數維為 $\sin(\omega_k t)$、奇數維為 $\cos(\omega_k t)$，每對 $(\sin,\cos)$ 如同單位圓上不同轉速的時鐘指針來標記位置。

維持深層網路穩定的兩大技術為殘差連結與正規化。ResNet 殘差連結（Skip Connection）將目標改寫為 $z + \ell(z)$，使網路層只需專注學尚未學到的殘差 $\ell(z) = f(z) - z$，讓高維 Loss Landscape 更平順好優化。

正規化（Normalization）方面，早期有依整批資料計算平均與標準差的 Batch Norm；原版 Transformer 採對單筆特徵向量內部計算的 Layer Norm（$\hat{x}_i = \frac{x_i - \mu}{\sqrt{\sigma^2 + \varepsilon}}$ 再乘 $\gamma$ 加 $\beta$）；Llama 等現代 LLM 簡化為只除以均方根的 RMS Norm；近期 Meta 則提出無需統計量的 Dynamic Tanh（$\text{DyT}(x)=\gamma \tanh(\alpha x)+\beta$）。

## 來源
- `05AI怎麼記得前面說過什麼？.pdf`（第 41–65 頁）

## 相關頁面
- [[transformer-and-attention]]
- [[word-embedding-and-word2vec]]
- [[gradient-descent]]
