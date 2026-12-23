---
title: 我做了一個開源 PDF 雙語翻譯工具，讓學生和上班族免費翻譯論文
published: 2026-12-22
description: 給要讀英文論文的學生和上班族，免費使用。拖進 PDF，左邊看原稿、右邊看繁中。這篇用前後對比圖，記錄翻譯後疊字、錯欄、公式跑位、引用點不到和程式碼掉縮排，我各是怎麼修的。
image: /images/posts/pdf-bilingual-translator/reader.webp
tags: ["PDF", "Python", "AI 工具", "開源專案"]
category: "💻 技術實戰"
---

我做了一個開源的 PDF 雙語翻譯工具，給要讀英文論文的學生和上班族免費使用。把 PDF 拖進去，左邊是原稿，右邊是同一頁的繁體中文。翻譯可以接自己的 API、本機模型，或免金鑰的 Google 渠道。

- **GitHub 專案**：[Typelin/pdf-bilingual-translator](https://github.com/Typelin/pdf-bilingual-translator)
- **下載**：[Windows 免安裝版](https://github.com/Typelin/pdf-bilingual-translator/releases/latest)
- **作品集**：[修正前後的互動對照](https://dev.typelin.me/#pdf-bilingual-translator)

![閱讀器搜尋 key，左側原文和右側譯文的「金鑰」同步標成橘色。](/images/posts/pdf-bilingual-translator/paired-search-preview.webp)

*左右頁面對齊，搜尋英文術語 key，右邊譯文的「金鑰」會一起標亮。*

版面分析和翻譯流程來自 [PDFMathTranslate-next](https://github.com/PDFMathTranslate/PDFMathTranslate-next) 和 [BabelDOC](https://github.com/funstory-ai/BabelDOC) 這兩個開源專案。我做的是閱讀器、書庫和使用流程，還有最花時間的一塊：**把翻譯後壞掉的版面修好**。

PDF 只記錄每個字畫在哪裡，不一定記錄它屬於哪一欄、哪一格、哪個符號。英文換成中文，句子長短一變，這些關係就斷了。下面是我遇到的五種狀況，每一種都附修正前後的實際輸出。

## 一、兩欄的字疊在一起

![同一篇論文的首頁。修正前作者、摘要和右欄文字互相重疊，修正後各自回到原本的位置。](/images/posts/pdf-bilingual-translator/columns-pair.webp)

*修正後還有小瑕疵：標題第二行沒有置中，右欄有一處英文沒翻到。資料來源：[arXiv:2210.08904](https://arxiv.org/abs/2210.08904)*

**遇到的問題：** 版面模型有時會把左右兩欄框成同一塊。引擎就把左欄第一行和右欄第一行當成同一句話，混在一起翻譯，再用整頁的寬度排回去，蓋住旁邊那一欄。

**怎麼修的：** 送翻之前先檢查每個文字框。如果中間有一條從上到下都沒有字的空白，兩邊又各有好幾行文字，那就是欄與欄的間隔，[從那裡切成兩框](https://github.com/Typelin/pdf-bilingual-translator/blob/v1.1.1/app/layout_fix.py#L1643)，各翻各的。

## 二、表格的數字黏在一起

![同一列的四個分數。修正前前兩個分數黏在一起，修正後各自成欄。](/images/posts/pdf-bilingual-translator/score-pair.webp)

**遇到的問題：** 引擎把表格裡的每一行當成獨立文字重新排版，不知道隔壁欄從哪裡開始。前一格的中文變長，就把後面的數字推過去。數字沒有翻錯，兩個分數黏成一個，讀者還是會讀錯。

**怎麼修的：** 從原稿讀出橫線、直線和欄距，[推算每一格的範圍](https://github.com/Typelin/pdf-bilingual-translator/blob/v1.1.1/app/table_cells.py)，再把譯文放回自己的格子。放得下就排成一行，放不下才縮小字級。判斷不出表格結構時保持原狀，避免越修越錯。

![論文第 6 頁的三張表格，左邊英文、右邊繁中，欄位和數字逐列對齊。](/images/posts/pdf-bilingual-translator/tables-page.webp)

*現在的整頁輸出。資料來源：[arXiv:2612.18528](https://arxiv.org/abs/2612.18528)*

## 三、公式的符號跑位

![上標修正前後。原本重疊的 ℝ 和 H 恢復原稿間距。](/images/posts/pdf-bilingual-translator/superscript-pair.webp)

**遇到的問題：** 一個公式在 PDF 裡是許多零件：字母、上下標、帽號，連分數線都是另外畫的一條線。中文重排時，這些零件各走各的。

**怎麼修的：** 我試了三種做法。

1. **哪個符號歪了就修哪個。** 修好上標，分數線留在原地；修好分數線，括號又跑掉。
2. **把原稿的公式整塊剪下來貼回去。** 畫面變好看了，底下卻多一層重複的文字，複製出來是亂的。
3. **讓整組公式一起搬家。** 送翻前先[認出哪些字形屬於同一組](https://github.com/Typelin/pdf-bilingual-translator/blob/v1.1.1/app/formula_groups.py)，用一段等寬的占位字代替它排版，中文排好後再[把原稿的字形和線條放回去](https://github.com/Typelin/pdf-bilingual-translator/blob/v1.1.1/app/formula_restore.py)。最後採用的是這種。

![主成分迴歸論文第 3 頁，分數、求和、上下標與公式編號左右對照。](/images/posts/pdf-bilingual-translator/math-page.webp)

*現在的整頁輸出。資料來源：[arXiv:2301.01543](https://arxiv.org/abs/2301.01543)*

### 帽號掉在句首和句尾

![修正前兩個帽號掉在句首和句尾，修正後回到各自的 β 上方。](/images/posts/pdf-bilingual-translator/hat-pair.webp)

**遇到的問題：** 1.1.0 上線當晚，自動化測試全部通過，我再看一次輸出，才發現有帽號離開了字母。在這篇論文裡，β 是要估計的參數，β̂ 是估計出來的值，少了帽號意思就變了。

**怎麼修的：** 我一開始把帽號配給它後面的第一個 β。但句尾那個帽號後面有兩個 β，它屬於第二個，這條規則會戴錯。後來改成[回頭查原稿的字形順序和字型](https://github.com/Typelin/pdf-bilingual-translator/blob/v1.1.1/app/reflow.py)，確認帽號原本在誰頭上，只有一個符合才移動。

## 四、引用點下去沒反應

![修正前的點擊範圍落在編號 5 下方，修正後兩個紅框對準編號 5 和 6。](/images/posts/pdf-bilingual-translator/citation-pair.webp)

*綠框是引用文字，紅框是實際能點的範圍。*

**遇到的問題：** PDF 的連結是一塊透明的矩形，和文字分開存放。中文重排後文字移動了，矩形還留在英文的位置。

**怎麼修的：** 等所有排版修正都做完，再[用譯文裡引用編號的新位置重畫矩形](https://github.com/Typelin/pdf-bilingual-translator/blob/v1.1.1/app/pdf_style.py)。如果模型漏翻了某個編號，譯文那側就不放連結，免得點了亂跳。

## 五、程式碼貼上就沒了縮排

![初版貼出的八行 Python 全部靠左，修正後方法縮排四格、方法內文八格。](/images/posts/pdf-bilingual-translator/python-pair.webp)

*兩邊都是從閱讀器複製、貼進編輯器的結果。*

**遇到的問題：** PDF 只要指定每行從哪裡開始畫，看起來就有縮排，底下不一定真的有空格。光看頁面找不到這個問題，貼進編輯器才會發現 Python 直接語法錯誤。

**怎麼修的：** 閱讀器在[按下複製時](https://github.com/Typelin/pdf-bilingual-translator/blob/v1.1.1/app/static/reader.js#L167)量每行的起點，換算成幾個字寬，再補回空格。只有結構像程式的選取範圍才處理，一般段落不會被塞進多餘的空白。

## 還沒解決的問題

![MR60BHA2 規格書第 3 腳 HOLD 的說明，譯文第二行多出「此裝置」三個字。](/images/posts/pdf-bilingual-translator/hold-open-issue.webp)

*[60GHz 專案](https://60gigahertz.uk/demo)使用的 MR60BHA2 規格書，用 1.1.1 重新翻譯。*

- **儲存格裡的句子跨兩行時，可能翻出多餘的字。** 上圖 HOLD 的說明原本是一句話，被拆成兩行分開翻，第二行的 the device 就變成多出來的「此裝置」。
- **沒有框線的密集表格**和部分行內公式仍可能移位。
- **1.1.1 之前就已經打亂的分式**，單靠重開文件修不回來，需要重新翻譯那幾頁。
- **純圖片的掃描檔**要先做 OCR。

譯文出自模型，重要的數字和公式還是要核對，所以原稿會一直留在左邊。

## 試用

1. 在 Windows 10／11 x64 [下載 ZIP](https://github.com/Typelin/pdf-bilingual-translator/releases/latest)，解壓後雙擊 `啟動翻譯工具.bat`。第一次啟動會自動下載執行環境、版面模型和字型，裝好約 1.5 GB。
2. 選翻譯服務。公開文件可以用免金鑰的 Google 渠道，也能填自己的 API。文件不能外傳時，改用 LM Studio 或 Ollama 在自己電腦上翻。
3. 拖入 PDF，輸入頁碼 `1,6` 就只翻這兩頁。建議挑一頁有表格或公式的試試看。

前兩頁翻完就能開始讀，不必等整份。56 頁的 NIST FIPS 203，前兩頁約 48 秒，全部約 6.4 分鐘，實際時間依模型和服務商而定。

目前只譯成臺灣繁體中文，之後想開放自選目標語言。如果你翻到排壞的頁面，歡迎到 [GitHub Issues](https://github.com/Typelin/pdf-bilingual-translator/issues) 附上頁碼和可公開的 PDF。

更多資料：[使用說明](https://github.com/Typelin/pdf-bilingual-translator/blob/v1.1.1/使用說明.md) · [更新日誌](https://github.com/Typelin/pdf-bilingual-translator/blob/v1.1.1/CHANGELOG.md) · [量測數據](https://github.com/Typelin/pdf-bilingual-translator/blob/v1.1.1/docs/screenshots/acceptance/measurements.json)
