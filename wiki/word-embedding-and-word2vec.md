# Word Embedding 與 Word2Vec

## 重點摘要
- One-hot Encoding 僅是文字編號而不帶語意，Word Embedding 則將詞彙轉為有意義的特徵向量。
- 因難以直接定義「好的向量」，實務上常透過設計「代理任務」（Pretext Task）來訓練。
- Word2Vec 提出 CBOW（周圍猜中間）與 Skip-Gram（中間猜周圍）兩種代理任務。
- 訓練完成後，詞向量權重能捕捉語意關聯，甚至可進行向量類比運算。

## 內容
在語言模型中，若僅用 One-hot Encoding 將詞彙表示為僅有一個 1、其餘為 0 的向量，每個字之間彼此正交，完全無法表達詞彙的「意思」或相似性。我們希望把每個字或詞轉換成一個能表達語意特徵的實數向量（例如 128 維），這就稱為 Word Embedding（詞嵌入）。在更廣義的深度學習中，任何輸入資料（圖片、聲音、文字）經過神經網路中間隱藏層提取出的特徵代表向量，都可視為該輸入的 embedding（如提取 embedding 的前半部網路常稱為 Encoder）。

由於沒有人知道「標準答案」的特徵向量該長什麼樣子，無法直接做監督式訓練，因此常採用「代理任務」（Pretext Task）：設計一個「電腦必須先理解輸入內容才能答對」且容易取得大量訓練資料的小任務，訓練好之後再抽取中間隱藏層的輸出作為 embedding。

Google 團隊提出的 Word2Vec（Mikolov 等人，ICLR 2013）就是經典範例，包含兩種代理任務：（1）CBOW（Continuous Bag of Words）：用前後文周圍的字預測中間缺漏的字；（2）Skip-Gram：用中間的字去預測周圍出現的字。當模型訓練成功後，從 One-hot 向量乘上第一層權重矩陣 $W^T x = h$ 所得到的隱藏向量就是該字的 embedding，因此權重矩陣本身就如同儲存了詞彙語意的「記憶」。訓練後的空間會讓語意相近的字靠在一起，並展現「國王－男人＋女人 $\approx$ 皇后」、「巴黎對法國如同羅馬對義大利」等幾何類比特性。而在現代 Transformer 架構中，通常不另行訓練 Word2Vec，而是直接加入一層 embedding 層隨模型一同訓練。

## 來源
- `04LLM只是在猜下一個字？.pdf`（第 49、66–83 頁）
- `11從VAE開始的冒險旅程.pdf`（第 5–16 頁）

## 相關頁面
- [[function-learning-machine]]
- [[transformer-and-attention]]
- [[positional-encoding-and-stability]]
- [[tokenizer-and-bpe]]
- [[rag]]
- [[autoencoder-and-vae]]
