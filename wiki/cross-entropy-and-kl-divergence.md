# Cross Entropy 與 KL 散度

## 重點摘要
- 資訊量（驚訝指數）為 $-\log P(x)$，機率越低越令人驚訝、資訊量越大。
- Entropy（熵）為平均資訊量 $H(P)=-\sum p_i \log p_i$，常用來表示亂度。
- Cross Entropy 只懲罰正確類別預測機率太低的情況，比 MSE 更適合分類問題。
- KL 散度 $D_{KL}(P\|Q)=H(P,Q)-H(P)$ 衡量兩分佈的真實差距，適用知識蒸餾等 Soft Target 任務。

## 內容
在分類問題中，均方差（MSE）會受到錯誤類別間機率分配影響（例如 `[0.6,0.3,0.1]` 與 `[0.6,0.2,0.2]` 算出的 MSE 不同），但我們其實只在意正確答案的得分。為此需引入資訊理論：事件發生機率 $p$ 越低，發生時越驚訝，定義其資訊量為 $I(x)=-\log P(x)$。將所有事件資訊量依機率取期望值即為 Shannon Entropy（熵）：$H(P)=-\sum_{i=1}^n p_i \log p_i$，單一確定事件熵為 0。

比較真實分佈 $P=(y_1,\dots,y_n)$ 與模型分佈 $Q=(\hat{y}_1,\dots,\hat{y}_n)$ 的 Cross Entropy 為 $H(P,Q)=-\sum_{i=1}^n y_i \log \hat{y}_i$。當正確答案為 One-hot（只有第 $i$ 類為 1）時，式子簡化為 $-\log \hat{y}_i$：正確答案得分越低，扣分就越大。

當 $Q=P$ 時 Cross Entropy 達最小值 $H(P)$（不一定為 0）。若減去真實分佈自身的熵 $H(P)$，便得到 Kullback-Leibler Divergence（KL 散度）：$D_{KL}(P\|Q)=H(P,Q)-H(P)$，當 $Q=P$ 時為 0。在做模型蒸餾、讓學生模型學習老師模型的機率分佈（Soft Target）時，KL 散度能精確反映兩者差距的量級。

## 來源
- `03AI為什麼每次都不一樣？.pdf`（第 59–90 頁）

## 相關頁面
- [[loss-function-and-softmax]]
- [[gradient-descent]]
- [[sampling-temperature-topk-topp]]
