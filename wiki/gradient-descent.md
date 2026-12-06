# 梯度下降法（Gradient Descent）

## 重點摘要
- 梯度下降法是調整神經網路參數以最小化 Loss Function 的萬用學習法，在神經網路中也稱反向傳播法。
- 透過計算 Loss 函數的切線斜率（導數），能得知應往參數增加還是減少的方向尋找極小值。
- 每次更新參數須乘上「學習率」（Learning Rate, $\eta$），避免跨步太大而跑過頭。
- 多參數模型透過「偏微分」組成梯度向量 $\nabla L$，一次更新所有權重與偏值。

## 內容
決定好模型架構與 Loss Function $L(\theta)$ 後，需要一個方法系統性地調整所有參數 $\theta = \{w_1, w_2, \dots, b_1, \dots\}$ 來讓誤差越來越小，這個通用方法就是梯度下降法（Gradient Descent）；在神經網路的計算特性下，也稱為反向傳播法（Backpropagation，教材未展開鏈鎖律細節推導）。

為了理解原理，先假設模型只有一個參數 $w$。在目前數值處計算 $L(w)$ 的切線斜率 $L'(w) = \frac{dL}{dw}$：若斜率小於 0，代表極小值在右側（需增加 $w$）；若斜率大於 0，代表極小值在左側（需減少 $w$）。換言之，切線斜率指向極大值方向，我們必須往「反方向」移動。為防止步伐太大而越過最低點來回震盪，會乘上一個小小的學習率（Learning Rate）$\eta$，更新公式為 $w \leftarrow w - \eta \frac{dL}{dw}$。

當神經網路擁有大量參數時，數學上的處理方式是「假裝只有一個參數」：固定其餘所有參數的數值，只對目標參數（如 $w_1$）微分，這就是偏微分 $\frac{\partial L}{\partial w_1}$。將 Loss 對所有參數的偏微分收集成一個向量，稱為梯度（Gradient），記為 $\nabla L$。梯度下降法的最終更新規則即為 $\theta \leftarrow \theta - \eta \nabla L$。無論模型架構或 Loss 函數為何，都能用此方法訓練。教材亦補充，在真實的高維度空間中，神經網路的學習往往屬於「外插」而非單純的內插（Balestriero 等人，2021）。

## 來源
- `02神經網路的概念.pdf`（第 75–107 頁）

## 相關頁面
- [[neural-network-basics]]
- [[loss-function-and-softmax]]
- [[cross-entropy-and-kl-divergence]]
