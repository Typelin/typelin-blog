---
title: PDF 雙語翻譯工具開發記：翻完一篇論文，怎麼保住原來的版面？
published: 2026-12-22
description: 我想邊讀繁中、邊核對英文，不必每次都回到另一份 PDF 找同一行。做出雙語閱讀器之後，我才發現，有些排版錯誤要等到複製程式碼、點下引用才看得出來。
image: /images/posts/pdf-bilingual-translator/reader.webp
tags: ["PDF", "Python", "AI 工具", "開源專案"]
category: "💻 技術實戰"
---

## 一、專案介紹：把原稿留在譯文旁邊

讀論文時，我通常先看繁中，遇到關鍵數字或公式，再回頭查英文。兩份 PDF 開在不同視窗裡，切回原稿時，常得從段落開頭一路找，才知道剛才那句話對應哪一行。

為了省掉這一步，我做了 **PDF Bilingual Translator**。把英文 PDF 拖進去，閱讀器左邊顯示原稿，右邊顯示同一頁的繁中譯文。搜尋一個英文術語，還能在另一側看到對應的中文。

**GitHub 專案**\
[Typelin/pdf-bilingual-translator](https://github.com/Typelin/pdf-bilingual-translator)

[下載 Windows 版](https://github.com/Typelin/pdf-bilingual-translator/releases/latest) · [在作品集切換修正前後的畫面](https://dev.typelin.me/#pdf-bilingual-translator)

![閱讀器搜尋 key，左側原文和右側譯文的「金鑰」同步標成橘色。](/images/posts/pdf-bilingual-translator/paired-search-preview.png)

上圖是我在技術文件裡搜尋 **key** 的結果。按下 Enter，兩邊會一起跳到下一組。搜尋時，閱讀器用已有的術語表和內建詞彙比對同頁位置，不必再呼叫翻譯模型。

### 翻譯引擎做了什麼？我又做了什麼？

我採用 [PDFMathTranslate-next](https://github.com/PDFMathTranslate/PDFMathTranslate-next) 和 [BabelDOC](https://github.com/funstory-ai/BabelDOC) 處理版面分析與翻譯流程，讓使用者自己選雲端 API 或本機模型。

我負責的是從匯入到閱讀的這一段：在電腦上管理書庫，把長文件分批送翻，讓前兩頁先開放閱讀，再用 PDF.js 顯示原文和譯文。後來，為了讓下載的 PDF 和閱讀器裡的內容都能正常使用，我又得分別處理排版、連結和複製行為。

## 二、工程難題：文字都在，為什麼還會讀錯？

拿我在 [60GHz 專案](https://60gigahertz.uk/demo)使用的 MR60BHA2 來說。規格書第 6 頁有 31 列接腳資料。下圖是其中一小段，注意第 2 腳 WP 和第 3 腳 HOLD。

![MR60BHA2 規格書原文與譯文局部。第 2 腳 WP 的說明是寫入保護，低電位有效；第 3 腳是 HOLD。](/images/posts/pdf-bilingual-translator/mr60-pinout.webp)

「寫入保護，低電位有效」這句話翻得對，還得排在 **WP** 這一列。只要往下錯一格，讀者就會以為它在說 HOLD。

這張接腳表有格線可以對照。換成論文，很多關係只靠一點空白、一個上標，或一塊看不見的點擊區來表達。我在測試時遇到了三種不同的錯：

- **看得見的錯位。** 論文排行榜有四個分數，前兩個卻擠成了 `78.781.9`。另一篇論文裡，變數換到了下一行，帽號卻留在上一行。
- **點下去才發現的錯位。** 譯文中的引用編號清清楚楚，點它沒反應，反而點下面的空白才會跳頁。
- **貼上才發現的錯位。** Python 範例在閱讀器裡有兩層縮排，貼進編輯器後，八行程式全靠左。

PDF 可以指定每個字畫在哪裡，卻未必記錄它屬於哪個儲存格、和哪個符號成對，或行首原本有幾個空格。翻成中文後，句子長短和換行位置都變了，原本靠位置表達的關係也就跟著變了。

## 三、解法：該改 PDF，還是改閱讀器？

我把同一份譯文拿來做三件事：看頁面、點連結、複製文字。**哪一步開始出錯，就從那一步往回查。** 表格和公式在頁面上已經排錯，必須修正輸出的 PDF；程式碼只有貼上才出錯，就不必動原稿或重翻整份文件。

### 表格：先找欄界，再排中文

v1.0.1 處理有框線的演算法時，我保留了行號、公式和縮排，只翻開頭的說明句。這個做法不能直接套到接腳表，因為讀者要看的正是每一格裡的中文說明。

到了 v1.1.0，我改用原稿的框線和欄界[計算每個儲存格的可用寬度](https://github.com/Typelin/pdf-bilingual-translator/blob/v1.1.1/app/table_cells.py)。翻譯後的文字可以在格內換行，相鄰的數字則要各自留在原來的欄位。

![同一列的四個分數：修正前前兩欄擠成 78.781.9，修正後分別是 78.7、81.9、80.0、83.1。](/images/posts/pdf-bilingual-translator/score-pair.webp)

回到這張排行榜，第一個分數是 **78.7**，第二個是 **81.9**。修正後兩者相隔 6.55 pt，從 PDF 擷取文字時也能分別讀出這兩個值。

### 公式：先確認符號屬於誰

下圖的 ℝ 和右上角的 H 原本是一組。重排時，ℝ 往右移，壓住了 H。我讓[相關的數學字形一起移動](https://github.com/Typelin/pdf-bilingual-translator/blob/v1.1.1/app/formula_groups.py)，兩個字的起點間距才回到原稿的 7.879 pt。

![上標修正前後：原本重疊的 ℝ 和 H 恢復原稿間距。](/images/posts/pdf-bilingual-translator/superscript-pair.webp)

接著，我在一篇[主成分迴歸論文](https://arxiv.org/abs/2301.01543)遇到更難判斷的情況。看下圖第一行，第一個 β 帶帽號，表示估計量；後面那個 β 沒有帽號，表示要估計的參數。

![v1.1.1 的譯文：第一行有兩個 β，只有前一個帶帽號。](/images/posts/pdf-bilingual-translator/beta.png)

有些 PDF 把帽號和字母分開存。兩者一旦跨行，離帽號最近的 β 可能剛好是錯的那一個。到 v1.1.1，我讓程式回頭核對**原稿的字形順序和字型**。只有一個變數符合才移動帽號；有兩種可能就保留原狀。

### 引用：等文字排好，再決定哪裡能點

下圖的綠框是引用編號，紅框是實際可點的範圍。上半部的 [5] 已經隨譯文換行，紅框還留在舊位置。

![修正前的點擊範圍落在編號 5 下方；修正後兩個紅框對準編號 5 和 6。](/images/posts/pdf-bilingual-translator/citation-pair.webp)

PDF 把連結和文字分開存，所以我把[連結定位](https://github.com/Typelin/pdf-bilingual-translator/blob/v1.1.1/app/pdf_style.py)留到重排完成後才做。找到譯文中的引用編號，再用它的新位置設定點擊範圍。若模型漏翻了編號，就只保留原文那邊的連結，避免在譯文裡留下一塊隱形按鈕。

### 程式碼：按下複製時才還原空格

下面兩次測試用同一份 Python 速查表譯文、同一版 Chromium，只換了閱讀器。圖裡比較的是**貼進編輯器的結果**。看第二行的 `def` 和下一行的 `self.name`，就能看出差別。

![初版貼出的八行 Python 全部靠左，修正後方法縮排四格、方法內文八格。](/images/posts/pdf-bilingual-translator/python-pair.webp)

PDF 只要指定每一行的起點，就能顯示縮排。瀏覽器複製文字時，卻未必有空格可以帶走。

我在[閱讀器的複製功能](https://github.com/Typelin/pdf-bilingual-translator/blob/v1.1.1/app/code_spaces.py)加了一個判斷：如果這段程式碼使用等寬字型，就比較每行的起點。假設一行比基準位置往右四個字寬，複製時就在行首補四格。找不到穩定的欄距時，仍交給瀏覽器處理，避免替一般段落亂加空白。

## 四、驗證：怎麼知道下一版沒把它改壞？

一開始，我把原稿和譯文並排看。遇到引用和縮排問題後，我多加了一個要求：**測試得做完讀者接下來的動作。**

- **複製程式碼。** 在 Chromium 選取同一段 Python，複製再貼上。修正後保留四格、八格縮排和兩個空行。最後用 `ast.parse` 確認語法能解析，不執行貼上的程式。
- **點擊引用。** 取同一份文件的 3 個引用，換 4 種字型，分別測譯文 PDF、雙語 PDF 左欄和右欄。36 次都跳到預期的第 50 頁。
- **重開舊文件。** 用 50 份歷史譯文（含同篇不同批次）共 367 頁測試帽號修正。第一遍調整了 13 頁上的 37 個帽號，其他字形的位置和順序不變。第二遍沒有再改動任何帽號。

最後這項測試特別重要。舊書庫升級後會重新套用排版修正，假如每跑一次就多挪一點，文件開得越多次，公式就越偏。

回放也留下了一個沒解決的案例：有份舊譯文的帽號回到正確位置了，分式和下標的順序卻早已打亂。只看帽號的測試結果，會漏掉這種錯誤。這也是我一直把原稿留在旁邊的原因。

[查看原始截圖與量測資料](https://github.com/Typelin/pdf-bilingual-translator/blob/v1.1.1/README.zh-TW.md) · [查看各版本改動](https://github.com/Typelin/pdf-bilingual-translator/blob/v1.1.1/CHANGELOG.md)

## 五、使用方式：先挑兩頁試翻

1. **啟動工具。** 在 Windows 10／11 x64 [下載 ZIP](https://github.com/Typelin/pdf-bilingual-translator/releases/latest)，解壓後雙擊 `啟動翻譯工具.bat`。第一次啟動需要連網，會自動安裝 Python、模型和字型，裝好約占 1.5 GB。
2. **選翻譯服務。** 公開文件可以先試免金鑰的 Google 渠道，也可以接自己的 API。雲端服務會收到待翻譯文字；文件不能外傳時，請確認 LM Studio 或 Ollama 連到自己電腦上的模型。
3. **選頁試翻。** 拖入能選取文字的 PDF，挑摘要和一頁有表格或公式的內容。輸入 `1,6` 就只翻第 1 和第 6 頁，封面也算一頁。純圖片掃描檔要先做 OCR。

目前目標語言是臺灣繁中。想列印就下載「譯文 PDF」，保留原本頁寬；想離線對照就選「雙語 PDF」，每頁左英右中，頁數不變。

![閱讀器的下載選單，可匯出原寬譯文 PDF 或加寬雙語 PDF。](/images/posts/pdf-bilingual-translator/reader-export.png)

如果已經用 v1.1.0 翻過文件，從「設定 → 軟體更新」升級到 v1.1.1，重開書庫裡的文件就能套用排版修正，不必重新翻譯。先前另存的 PDF 則要重新下載。[完整使用說明](https://github.com/Typelin/pdf-bilingual-translator/blob/v1.1.1/使用說明.md)也整理了續翻、手機配對和舊版升級步驟。
