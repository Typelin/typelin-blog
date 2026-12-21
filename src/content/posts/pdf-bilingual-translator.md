---
title: 為了對照英文論文和規格書，我做了一個 PDF 雙語翻譯工具
published: 2026-12-22
description: 我習慣先讀繁中，遇到公式、數字或接腳定義再回頭查英文。每次切回原稿，都得重新找一次剛才讀到的那一行。我想省掉的就是這一步。
image: /images/posts/pdf-bilingual-translator/reader.webp
tags: ["PDF", "Python", "AI 工具", "開源專案"]
category: "💻 技術實戰"
---

為了能邊讀繁中、邊核對英文，我做了 **PDF Bilingual Translator**。把論文拖進去，左邊保留原稿，右邊顯示同一頁的譯文。

**GitHub 專案**：[Typelin/pdf-bilingual-translator](https://github.com/Typelin/pdf-bilingual-translator)

[下載 Windows 版](https://github.com/Typelin/pdf-bilingual-translator/releases/latest) · [互動比較修正前後](https://dev.typelin.me/#pdf-bilingual-translator)

Windows 10／11 x64 · 臺灣繁中 · AGPL-3.0 開源

## 雷達模組的寫入保護是哪一腳？

我的 [60GHz 專案](https://60gigahertz.uk/demo)用的是 MR60BHA2。翻到規格書第 6 頁，光是接腳表就有 31 列。要確認寫入保護怎麼觸發，得把腳位編號、代號和說明放在一起看。

![MR60BHA2 規格書第 6 頁局部。對照英文和繁中，第 2 腳 WP 都在同一列，說明是寫入保護、低電位有效。](/images/posts/pdf-bilingual-translator/mr60-pinout.webp)

看**第 2 腳 WP**，英文是 *Write protection active low*，譯文是「寫入保護，低電位有效」。如果說明往下偏一列，就會對到第 3 腳 HOLD。就算每個字都翻對了，我還是會查錯腳位。

## 第一版先解決「怎麼讀」

我用 [PDFMathTranslate-next](https://github.com/PDFMathTranslate/PDFMathTranslate-next) 和 [BabelDOC](https://github.com/funstory-ai/BabelDOC) 分析版面、翻譯內文，再用 PDF.js 顯示原稿和譯文。我自己做了本機書庫、分批翻譯和雙語閱讀器。

長文件先翻兩頁，讓我能先讀摘要，再決定要不要繼續。拿 56 頁的 FIPS 203 來測，前兩頁約 48 秒就能讀，整份則花了約 6 分 24 秒。這次用的是 OpenAI 相容 API，關閉思考與術語表，併發數設為 8。

有時我只記得某個詞的英文。按 Ctrl+F 搜尋 **key**，就能在另一側看到「金鑰」出現在哪裡。橘色是目前這一組，按 Enter 會跳到下一組。

![在 FIPS 203 的定義表搜尋 key，原文和同一列的「金鑰」一起標成橘色。](/images/posts/pdf-bilingual-translator/paired-search-preview.png)

搜尋會用現有的術語表和內建詞彙比對同頁位置，不必再問模型。遇到同一個字有好幾種譯法，兩邊就不一定配得上。

## 從 v1.0.1 到 v1.1.0，哪些內容該留在原位？

第一個取捨出現在論文的演算法框。框裡有行號、縮排和公式，把整段當成一般英文重排，連「第幾行屬於哪一層迴圈」都可能看不出來。到了 v1.0.1，我讓有橫線和行號的演算法框保留原樣，只翻開頭的說明句。

這招用在表格上就不夠了。接腳說明得翻成中文，分數卻得留在自己的欄位。到了 v1.1.0，我把幾個容易混在一起的問題分開處理。

### 表格裡的四個分數，只剩三串數字

下面這列原本有四個分數。早期譯文的前兩欄擠成了 **78.781.9**。如果要把結果抄進試算表，第一個數字該在哪裡斷開？

![同一列實驗結果，修正前頭兩欄黏在一起，修正後可分別讀出 78.7、81.9、80.0 和 83.1。](/images/posts/pdf-bilingual-translator/score-pair.webp)

我改用原稿的框線和欄界[計算每一格能放多少字](https://github.com/Typelin/pdf-bilingual-translator/blob/v1.1.1/app/table_cells.py)。修完後，78.7 和 81.9 之間隔了 6.55 pt。再從輸出的 PDF 擷取文字，這次能分別讀到兩個值。

### 點不到引用，卻點得到下面的空白

這張圖裡，**綠框是引用編號，紅框是滑鼠能點的地方**。看上半部的 [5]，連結其實在下一行的空白處。

![引用位置對照：初版的紅框落在編號 5 下方，修正後兩個紅框分別套住 5 和 6。](/images/posts/pdf-bilingual-translator/citation-pair.webp)

PDF 把文字和連結分開存。英文翻成中文，句子換行了，連結卻還記著舊座標。我改在排版完成後，按引用編號實際落下的位置重設點擊範圍。譯文若漏了編號，就只保留原文那一側的連結。

我拿這份文件的 3 個引用，換 4 種字型，在譯文 PDF、雙語 PDF 左右兩欄各測一次。36 次都跳到預期的第 50 頁。

### 複製 Python，貼上後縮排全沒了

下面兩次複製用的是**同一份譯文、同一版 Chromium**，只換了閱讀器。看第二行的 `def` 和它底下的 `self.name`。

![同一段 Python 的貼上結果。初版八行全部靠左，修正後方法縮排四格、方法內文八格。](/images/posts/pdf-bilingual-translator/python-pair.webp)

PDF 可以靠字元的位置呈現縮排，文字裡卻未必有空格。所以這次我改的是[閱讀器的複製功能](https://github.com/Typelin/pdf-bilingual-translator/blob/v1.1.1/app/code_spaces.py)。遇到等寬程式碼，就用字元寬度和每行的起點推算該補幾格；看不出固定欄距時，仍交給瀏覽器複製。

這段範例貼回去之後，四格、八格縮排和兩個空行都回來了。我用 Python 的 `ast.parse` 檢查貼出的文字，確認語法能解析，全程不必執行範例。

## v1.1.1：同一行有兩個 β，帽號該放哪裡？

在前一版，我已經把公式裡需要一起移動的字形分組。像下圖的 ℝ 和上標 H，修正後兩個字的起點相距 7.879 pt，和原稿一樣。

![早期重排時 ℝ 與右上角的 H 重疊，修正後兩個字形分開。](/images/posts/pdf-bilingual-translator/superscript-pair.webp)

但在這篇[主成分迴歸論文](https://arxiv.org/abs/2301.01543)裡，光看距離就會出錯。看下面第一行：前一個 β 上面有帽號，代表估計量；後一個 β 沒有，是要估計的參數。

![v1.1.1 譯文局部：第一行的估計量帶帽號，後方的參數 β 不帶帽號。](/images/posts/pdf-bilingual-translator/beta.png)

有些 PDF 把帽號和字母分成兩個字形。譯文一換行，字母跑到下一行，帽號還留在原地。要是把它移到最近的 β 上，整句話就可能換了意思。

我在 [v1.1.1](https://github.com/Typelin/pdf-bilingual-translator/releases/tag/v1.1.1) 改用原稿的字形順序和字型核對。只有一個變數符合時才移動帽號；有兩個可能的答案，就維持原狀。

### 為什麼同一批文件要修兩次？

因為我希望舊書庫能直接套用新版排版。假如每開一次文件，程式就把帽號再挪一點，第一次看起來正確也沒用。

發布前，我把 50 份歷史譯文（含同篇不同批次）共 367 頁拿來重跑。第一遍調整了 13 頁上的 37 個帽號，其他字形的位置和順序都沒變。**第二遍沒有再移動任何一個帽號。**

這也留下了一個沒解決的例子：有份舊譯文的帽號歸位了，分式和下標的次序卻早已打亂。碰到這種公式，我還是會對照左邊的原稿。

[查看開發過程的量測與原始截圖](https://github.com/Typelin/pdf-bilingual-translator/blob/v1.1.1/README.zh-TW.md) · [各版本改動](https://github.com/Typelin/pdf-bilingual-translator/blob/v1.1.1/CHANGELOG.md)

## 用自己的 PDF 試翻兩頁

1. 在 Windows 10／11 x64 [下載 ZIP](https://github.com/Typelin/pdf-bilingual-translator/releases/latest)，解壓後雙擊 `啟動翻譯工具.bat`。首次啟動需要連網，會自動安裝 Python、模型和字型，裝好約占 1.5 GB。
2. 選翻譯服務。公開文件可以先試免金鑰的 Google 渠道，也可以用自己的 API。**雲端服務會收到待翻譯文字**；文件不能外傳時，請先確認 LM Studio 或 Ollama 連到自己電腦上的模型。
3. 拖入能選取文字的 PDF，挑摘要和一頁最想核對的內容。輸入 `1,6` 就只翻第 1 和第 6 頁，封面也算一頁。純掃描檔要先做 OCR。

工具目前譯成臺灣繁中。想列印就選「譯文 PDF」，保留原本頁寬；想帶著原稿一起讀，就選「雙語 PDF」，每頁左英右中，頁數不變。

![閱讀器的下載選單：可選原寬譯文 PDF，或把原文與譯文排在同一頁的雙語 PDF。](/images/posts/pdf-bilingual-translator/reader-export.png)

已經用 v1.1.0 翻過的文件，可以從「設定 → 軟體更新」升級，重開書庫裡的文件就能套用修正，不必再付一次翻譯費。先前另存的 PDF 要重新下載。舊版升級、手機配對和續翻步驟都放在[使用說明](https://github.com/Typelin/pdf-bilingual-translator/blob/v1.1.1/使用說明.md)。

如果只試一頁，我會挑接腳表那一頁。讀完「低電位有效」，能一眼確認它指的是第 2 腳 WP，這份譯文對我就有用了。
