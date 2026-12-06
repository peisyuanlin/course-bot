# 神經網路基礎與三大架構

## 重點摘要
- 深度學習的核心是神經網路，基本運算單元為「神經元」，透過權重、偏值與激發函數進行運算。
- 神經網路依隱藏層連結方式主要分為 DNN、CNN、RNN 三大架構，另有 Transformer 架構。
- Universal Approximation Theorem 證明單一隱藏層的神經網路理論上就能學會目標函數。
- 當代神經網路得以成功，仰賴大量數據、運算能力與易用的軟體框架（如 TensorFlow）三要件具足。

## 內容
神經網路是打造「函數學習機」的標準方法，其基本運算單元是「神經元」。每個神經元會接收若干輸入 $x_i$，先以學習而來的權重 $w_i$ 加權並加上偏值 $b$（$\sum w_i x_i + b$），由於純線性組合層層疊加後依然只是線性函數，因此必須再經過「激發函數」（Activation Function）$\phi$ 轉換後輸出 $h = \phi(\sum w_i x_i + b)$。常見激發函數包含現代常用的 ReLU，以及較早期使用的 Sigmoid 與 Gaussian。

將神經元放入一層層的隱藏層中，上一層的輸出就是下一層的輸入，每層輸出可視為電腦對輸入的理解。依隱藏層連結方式不同，神經網路主要有「3+1」種架構：（1）DNN（全連結層 Dense），前一層連結到下一層所有神經元，只需決定隱藏層層數與每層神經元數量；（2）CNN（卷積層 Conv），擅長圖形辨識；（3）RNN（遞歸層 LSTM、GRU），具有記憶結構；（4）Transformers。

數學上的 Universal Approximation Theorem 證明只要一個隱藏層便足以逼近目標函數。上世紀由 Geoffrey Hinton、Yann LeCun 與 Yoshua Bengio 推動的研究曾一度沉寂，LeCun 指出當時缺乏軟體工具、大量數據與電腦算力三大要件。如今這三項條件皆已具足，使用 Python 與 TensorFlow 即可用 `Sequential`、`Dense`、`SGD` 快速建立手寫數字（MNIST）辨識模型——將 $28\times 28$ 影像拉平為 784 維向量，經兩層 100 個 ReLU 神經元與 10 維 Softmax 輸出完成分類。

## 來源
- `02神經網路的概念.pdf`（第 28–57、108–122 頁）

## 相關頁面
- [[function-learning-machine]]
- [[loss-function-and-softmax]]
- [[gradient-descent]]
- [[rnn]]
- [[transformer-and-attention]]
