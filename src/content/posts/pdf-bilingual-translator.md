---
title: 我做了一個開源 PDF 雙語翻譯工具：原文譯文並排，AI 模型自由接
published: 2026-12-22
updated: 2027-01-02
description: 拖進一份英文 PDF，左邊是原稿，右邊是同一頁的繁體中文，表格、公式和圖都留在原位。OpenAI、Gemini、Claude、DeepSeek 的 API 都能接，也能用自己電腦上的模型；沒有金鑰也能先試。
image: /images/posts/pdf-bilingual-translator/reader.webp
tags: ["PDF", "Python", "AI 工具", "開源專案"]
category: "💻 技術實戰"
---

這是我用 Python、FastAPI 和 PDF.js 做的開源 PDF 雙語翻譯工具。把英文 PDF 拖進去，左邊是原稿，右邊是同一頁的繁體中文，表格、公式和圖都留在原本的位置。免費使用，Windows 解壓縮就能執行，目前版本是 1.1.3。

- **下載**：[Windows 免安裝版](https://github.com/Typelin/pdf-bilingual-translator/releases/latest)
- **原始碼**：[GitHub 專案頁](https://github.com/Typelin/pdf-bilingual-translator)（AGPL-3.0）
- **使用說明**：[安裝、設定與常見問題](https://github.com/Typelin/pdf-bilingual-translator/blob/v1.1.3/使用說明.md)
- **互動對照**：[在作品集拖曳比較修正前後](https://dev.typelin.me/#pdf-bilingual-translator)

## 有什麼功能

| 功能 | 可以做什麼 |
|---|---|
| **邊翻邊讀** | 前兩頁翻好就能開始讀，中途取消也能接續 |
| **只重翻指定頁** | 哪一頁翻得不好就重翻那一頁，其他頁的譯文不變 |
| **四種閱讀方式** | 左右對照、上下對照、只看譯文、只看原文 |
| **雙語搜尋** | 搜一次，原文和譯文一起標亮 |
| **章節目錄** | 中文、原文標題切換，跟著閱讀位置標亮 |
| **AI 模型自由接** | 雲端 API、自己電腦上的模型，或免金鑰試用 |
| **書庫** | 記住上次讀到的章節，手機掃 QR Code 也能接著讀 |
| **匯出 PDF** | 純譯文或左英右中，文字可以選取和複製 |
| **換字體** | 在自己的電腦上重排，不必重翻 |

## 用什麼做的

| 部分 | 使用的技術 |
|---|---|
| **後端** | Python 3.12、FastAPI |
| **閱讀器** | JavaScript、PDF.js |
| **版面分析與翻譯流程** | PDFMathTranslate-next、BabelDOC |
| **版面修補** | PyMuPDF，加上我自己寫的表格、公式、連結修補規則 |
| **翻譯模型** | OpenAI、Gemini、Claude、DeepSeek、LM Studio、Ollama，以及其他相容服務 |

閱讀器、書庫、使用流程和版面修補是我做的，版面分析和翻譯流程建立在 [PDFMathTranslate-next](https://github.com/PDFMathTranslate/PDFMathTranslate-next) 和 [BabelDOC](https://github.com/funstory-ai/BabelDOC) 這兩個開源專案上。

## 推薦給誰

- **要讀英文論文的學生**：先用中文看懂架構，要引用時再對照原句。
- **工作上要查規格書、技術文件的人**：表格和編號都在原位，查數字不用換檔案。
- **文件不能上傳的人**：接自己電腦上的模型，文字不會離開電腦。

如果你的 PDF 是純圖片的掃描檔，要先做過文字辨識（OCR）才能翻。

## 翻譯服務怎麼選

工具不綁定任何一家，AI 模型可以自己換。我的建議是這樣：

| 你的情況 | 推薦 | 要準備什麼 |
|---|---|---|
| **想先看看效果** | 免金鑰渠道 | 什麼都不用，但可能限流 |
| **要認真讀一篇論文** | 雲端 API | 一組 API 金鑰，費用由服務商計算 |
| **文件不能外傳** | 本機模型 | 先開好 LM Studio 或 Ollama |

雲端 API 支援 OpenAI、Gemini、Claude、DeepSeek，以及其他相容服務。專業詞彙多的論文，我會直接用雲端 API；免金鑰渠道適合試用，術語要多核對。

書庫、排版和匯出都在自己的電腦上處理。使用雲端服務時，要翻譯的文字會送到你選的那一家；API 金鑰存在 Windows 認證管理員，不會寫進設定檔。

## 三步開始

1. 在 Windows 10／11（x64）[下載 ZIP](https://github.com/Typelin/pdf-bilingual-translator/releases/latest)，整包解壓縮，雙擊 `啟動翻譯工具.bat`。第一次會自動下載執行環境、版面模型和字型，裝好約 1.5 GB，不必自己安裝 Python。
2. 依畫面選一個翻譯服務，按「測試連線」確認有譯文回來。
3. 拖入 PDF。第一次建議輸入頁碼，只翻一頁有表格或公式的試試看，例如 `1,6` 就是只翻第 1 和第 6 頁。

已經在用 1.1.0 以後的版本，可以直接在「設定 → 軟體更新」升級，書庫和設定都會保留。

## 為什麼做這個工具

讀英文論文，時間常常不是花在讀。複製一段貼去翻譯，斷行全亂；翻完切回來，又要找剛才讀到哪裡。改成整份丟給翻譯工具，換回來的可能是疊在一起的段落、錯欄的數字和散掉的公式。

我想要的是打開就能讀，有疑問時往左看一眼就是原文。

| 情況 | 以前 | 現在 |
|---|---|---|
| **翻譯** | 一段一段複製，斷行要自己接 | 整份拖進去，前兩頁翻好就開始讀 |
| **核對原文** | 在兩個視窗之間找同一段 | 同一頁左右並排 |
| **查術語** | 中文、英文各搜一次 | 搜一次，兩邊一起標亮 |
| **表格和公式** | 錯欄、重疊，要回頭看原稿 | 留在原本的位置 |
| **隔天繼續讀** | 重新找讀到哪一頁 | 打開就回到上次的章節 |

## 推薦的讀法

下面照我讀一篇論文的順序，介紹每個功能用在哪裡。

### 一、翻好前兩頁就開始讀

工具先翻前兩頁，翻完立刻顯示，後面的頁面在你閱讀時繼續補上。56 頁的 NIST FIPS 203，前兩頁約 48 秒，整份約 6.4 分鐘。中途取消也沒關係，翻好的頁面會留著，下次從沒翻的地方接續。

![翻譯進行中的閱讀器，左邊已顯示原文，右邊標示正在翻譯中，上方有進度。](/images/posts/pdf-bilingual-translator/streaming.webp)

### 二、先看目錄，掌握全文架構

側欄會列出整份文件的章節，點一下就捲到那一節。往下讀的時候，目前讀到的章節會跟著標亮。

章節標題可以切換中文或原文：先用中文看懂架構，要對照引用時再切回英文。有些 PDF 沒有內建目錄，工具會改列每一頁的標題；也可以換成縮圖，直接看畫面找圖表。

### 三、先快速讀，再逐段核對

第一遍用**只看譯文**，知道這篇在講什麼；遇到重要的段落，再切成**左右對照**看原句。視窗比較窄時可以用**上下對照**，要引用原文就切到**只看原文**。電腦預設是左右對照，手機預設只看譯文。

核對時發現某一頁翻得不好，按「重新翻譯」，填入那一頁的頁碼並勾選「略過快取」，就只會重翻那一頁，其他頁和術語表都留著。翻譯服務、模型和原文語言要跟上次一樣。

### 四、搜尋術語，確認前後翻得一致

輸入英文，原文和譯文會同時標出對應的位置；輸入中文也可以。論文裡一個詞出現幾十次時，可以逐處跳過去，確認前後是不是翻成同一個詞。

![閱讀器搜尋 key，左側原文和右側譯文的「金鑰」同步標成橘色。](/images/posts/pdf-bilingual-translator/paired-search-preview.webp)

*搜尋 key，右邊譯文的「金鑰」也一起標亮。*

### 五、下次接著讀，或匯出帶走

翻過的文件會收進書庫，下次打開就回到上次的章節。手機連上同一個 Wi-Fi，掃 QR Code 配對後也能接著讀。

![書庫首頁，列出四份文件的頁數、模型、耗時和上次讀到的章節。](/images/posts/pdf-bilingual-translator/library.webp)

閱讀器能匯出兩種 PDF：只有譯文，或左英右中的雙語版，文字都可以選取和複製。譯文字體有原稿風格、標楷體、微軟正黑體和新細明體，切換時在自己的電腦上重排，不必重翻。

## 版面修正前後對比

整個工具最花時間的一塊，是**把翻譯後壞掉的版面修好**。

PDF 看起來有段落、有表格，檔案裡通常只記著「這個字畫在這個座標」。哪些字屬於同一欄、同一格、同一個公式，多半要靠程式自己推回來。英文換成中文，句子長短一變，推錯的地方就會露出來。

| 問題 | 修正前 | 修正後 |
|---|---|---|
| **兩欄論文** | 左右欄混成一段，疊在一起 | 兩欄各自歸位 |
| **小標題** | 標題吃進半句內文 | 標題獨立一行，內文完整 |
| **表格** | 78.7 和 81.9 黏成 `78.781.9` | 每個數字回到自己的欄位 |
| **公式** | 上下標和帽號離開字母 | 整組公式一起移動 |
| **引用連結** | 能點的範圍落在文字下方 | 對準引用編號 |
| **程式碼** | 貼上後縮排全部消失 | 縮排照原樣保留 |

以下的對照圖都是工具的實際輸出。

### 兩欄：從疊在一起，到各自歸位

![同一篇論文的首頁。修正前作者、摘要和右欄文字互相重疊，修正後各自回到原本的位置。](/images/posts/pdf-bilingual-translator/columns-pair-v112.webp)

*修正後以 1.1.2 重新翻譯，右欄還有一處英文沒翻到。資料來源：[arXiv:2210.08904](https://arxiv.org/abs/2210.08904)*

**原因**：版面模型有時會把左右兩欄框成同一塊。引擎就把左欄第一行和右欄第一行接成一句話去翻，再用整頁的寬度排回來，蓋住旁邊那一欄。

**修法**：送翻之前先檢查每個文字框。中間如果有一條從上到下都沒有字的空白，兩邊又各有好幾行，那就是欄與欄的間隔，[從那裡切成兩框](https://github.com/Typelin/pdf-bilingual-translator/blob/v1.1.3/app/layout_fix.py#L1819)，各翻各的。

### 小標題：從吃進內文，到獨立一行

![小標題 3.2.2 的修正前後。修正前標題後面接著半句內文，teacher 被切成 teac 和 her；修正後標題獨立一行，內文完整。](/images/posts/pdf-bilingual-translator/heading-pair.webp)

*同一篇論文第 3 頁，1.1.1 和 1.1.2 各翻一次。資料來源：[FCL-Taco2，ICASSP 2021](https://doi.org/10.1109/ICASSP39728.2021.9414870)*

**原因**：小標題和內文幾乎貼在一起，標題的框往下多碰到一行。`teacher` 剛好在框的右緣被切開，`teac` 進了標題，`her` 留在內文，兩邊送去翻的都是殘缺的句子。

**修法**：送翻之前[把標題的框收回自己那一行](https://github.com/Typelin/pdf-bilingual-translator/blob/v1.1.3/app/layout_fix.py#L1424)。版面模型完全沒看到的小標題，也會[補上獨立的框](https://github.com/Typelin/pdf-bilingual-translator/blob/v1.1.3/app/heading_bounds.py)。

### 表格：從數字黏在一起，到逐欄對齊

![同一列的四個分數。修正前前兩個分數黏在一起，修正後各自成欄。](/images/posts/pdf-bilingual-translator/score-pair.webp)

*BERT 論文的排行榜。*

數字一個都沒翻錯，讀者卻會讀到錯的資料，比排版難看嚴重得多。

**原因**：引擎把表格的每一行當成獨立文字重排，不知道隔壁欄從哪裡開始。

**修法**：從原稿讀出橫線、直線和欄距，[推算每一格的範圍](https://github.com/Typelin/pdf-bilingual-translator/blob/v1.1.3/app/table_cells.py)，再把譯文放回自己的格子。放得下就排成一行，放不下才縮小字級；判斷不出表格結構時保持原狀，避免越修越錯。

![論文第 6 頁的三張表格，左邊英文、右邊繁中，欄位和數字逐列對齊。](/images/posts/pdf-bilingual-translator/tables-page.webp)

*修正後的整頁輸出。資料來源：[arXiv:2612.18528](https://arxiv.org/abs/2612.18528)*

### 公式：從零件散開，到整組搬家

![上標修正前後。原本重疊的 ℝ 和 H 恢復原稿間距。](/images/posts/pdf-bilingual-translator/superscript-pair.webp)

**原因**：一個公式在 PDF 裡是許多零件：字母、上下標、帽號，連分數線都是另外畫的一條線。中文重排時，這些零件會各自移動。

**修法**：這一塊我換了三種做法。

1. **哪個符號歪了就修哪個。** 修好上標，分數線留在原地；修好分數線，括號又跑掉。
2. **把原稿的公式整塊剪下來貼回去。** 畫面好看了，底下卻多一層重複的文字，複製出來是亂的。
3. **讓整組公式一起搬家。** 送翻前先[認出哪些字形屬於同一組](https://github.com/Typelin/pdf-bilingual-translator/blob/v1.1.3/app/formula_groups.py)，用一段等寬的占位字代替它排版，中文排好後再[把原稿的字形和線條放回去](https://github.com/Typelin/pdf-bilingual-translator/blob/v1.1.3/app/formula_restore.py)。

最後採用第三種。公式從頭到尾沒有送去翻譯，也沒有重畫，用的就是原稿的字形。

![主成分迴歸論文第 3 頁，分數、求和、上下標與公式編號左右對照。](/images/posts/pdf-bilingual-translator/math-page.webp)

*修正後的整頁輸出。資料來源：[arXiv:2301.01543](https://arxiv.org/abs/2301.01543)*

還有兩種情況，要另外處理。

**帽號掉了。** 1.1.0 上線當晚，自動化測試全部通過，我再看一次輸出，才發現有帽號離開了字母。在這篇論文裡，β 是要估計的參數，β̂ 是估計出來的值，少了帽號，意思就變了。

![修正前兩個帽號掉在句首和句尾，修正後回到各自的 β 上方。](/images/posts/pdf-bilingual-translator/hat-pair.webp)

我一開始把帽號配給它後面的第一個 β，但句尾那個帽號屬於第二個 β，這條規則會戴錯。後來改成[回頭查原稿的字形順序和字型](https://github.com/Typelin/pdf-bilingual-translator/blob/v1.1.3/app/reflow.py)，確認帽號原本在誰頭上，只有一個符合才移動。

**Word 論文的變數散開。** LaTeX 論文的數學符號有專用字型，很容易認出來；Word 匯出的論文常把變數排成一般字型，只有上下標是小字。工具把主體的 L 當成普通文字，只搬動旁邊的小字，結果 `GT` 和 `m`、`d`、`f` 散落在句子裡。

![公式說明文字的修正前後。修正前上標 GT 和下標離開變數 L，修正後每個變數的上下標都回到原位。](/images/posts/pdf-bilingual-translator/script-pair.webp)

1.1.2 改成連位置一起看：一個字母的右邊如果緊貼著一上一下兩排小字，就[把它們視為同一個公式](https://github.com/Typelin/pdf-bilingual-translator/blob/v1.1.3/app/script_join.py)一起搬動。

**分數線留在原地。** 行內公式的分數線和根號上的橫線，在 PDF 裡是另外畫的線條，不算文字。句子翻成中文後公式換了位置，線條卻沒有跟上，掉到下一行，看起來像多餘的底線。

![同一句譯文的修正前後。修正前分數線和根號橫線掉到下一行，修正後回到公式裡。](/images/posts/pdf-bilingual-translator/fraction-pair.webp)

*DDPM 論文第 4 頁，兩邊是同一份譯文。資料來源：[arXiv:2006.11239](https://arxiv.org/abs/2006.11239)*

1.1.3 會[拿線條附近的字形和原稿比對](https://github.com/Typelin/pdf-bilingual-translator/blob/v1.1.3/app/tex_marks.py)。附近的字都往同一個方向、移動同樣的距離，才把線條一起搬過去；只要有一個對不上就不動，免得誤搬表格的框線。

### 引用：從點了沒反應，到對準編號

![修正前的點擊範圍落在編號 5 下方，修正後兩個紅框對準編號 5 和 6。](/images/posts/pdf-bilingual-translator/citation-pair.webp)

*綠框是引用文字，紅框是實際能點的範圍。*

**原因**：PDF 的連結是一塊透明的矩形，和文字分開存放。中文重排後文字移動了，矩形還留在英文的位置。

**修法**：等所有排版修正都做完，再[依譯文裡引用編號的新位置重畫矩形](https://github.com/Typelin/pdf-bilingual-translator/blob/v1.1.3/app/pdf_style.py)。如果模型漏翻了某個編號，譯文那側就不放連結，免得點了亂跳。

### 程式碼：從縮排消失，到貼上就能用

![初版貼出的八行 Python 全部靠左，修正後方法縮排四格、方法內文八格。](/images/posts/pdf-bilingual-translator/python-pair.webp)

*兩邊都是從閱讀器複製、貼進編輯器的結果。*

**原因**：PDF 只要指定每行從哪裡開始畫，看起來就有縮排，底下不一定真的有空格。光看頁面找不到這種問題，貼進編輯器才會發現 Python 直接語法錯誤。

**修法**：[按下複製時](https://github.com/Typelin/pdf-bilingual-translator/blob/v1.1.3/app/static/reader.js#L167)量每行的起點，換算成幾個字寬，再補回空格。只有結構像程式的選取範圍才處理，一般段落不會被塞進多餘的空白。

## 怎麼確認沒有越修越壞

第一次驗收，我找了 20 份公開文件，共 124 頁，有論文、Python 教材、稅務表單和統計報表。逐頁對照原稿之後，**沒有一份合格**。上面那些修正，就是從這裡開始的。

後來我固定照三個原則做：

1. **不為單一論文寫例外。** 修補規則只看字形順序、字型和幾何位置；判斷不出唯一答案，就保留原本的輸出。
2. **每次改完都重跑舊文件。** 拿既有的譯文比較前後差異，回歸樣本後來累積到 27 份、220 頁。1.1.3 又用真實模型翻完 8 篇論文，共 169 頁，包括 75 頁的 GPT-3 論文。
3. **最後一定用眼睛看。** 帽號那次已經證明，測試通過和真的能讀是兩回事。

測試文件、量測方法和還沒涵蓋的範圍，都寫在[驗證紀錄](https://github.com/Typelin/pdf-bilingual-translator/blob/v1.1.3/docs/validation.zh-TW.md)。

## 目前的限制

- **儲存格裡的句子跨兩行時，可能翻出多餘的字。** 下圖 HOLD 的說明原本是一句話，被拆成兩行分開翻，第二行的 the device 就變成多出來的「裝置」。
- **沒有框線的密集表格**、部分行內公式，以及用線條畫的底線（例如 `conv3_1`）仍可能移位。
- **目前只譯成臺灣繁體中文**，匯出格式只有 PDF。

![MR60BHA2 規格書第 3 腳 HOLD 的說明，譯文第二行多出「裝置」兩個字。](/images/posts/pdf-bilingual-translator/hold-open-issue-v112.webp)

*[60GHz 專案](https://60gigahertz.uk/demo)使用的 MR60BHA2 規格書，以 1.1.2 翻譯。*

譯文出自模型，重要的數字和公式還是要核對。原稿一直留在左邊，就是為了這件事。

## 從一頁開始試

挑一篇你正在讀的論文，選有表格或公式的那一頁，翻完和原稿對照，就知道適不適合你。

- **下載**：[Windows 免安裝版](https://github.com/Typelin/pdf-bilingual-translator/releases/latest)
- **說明**：[使用說明](https://github.com/Typelin/pdf-bilingual-translator/blob/v1.1.3/使用說明.md) · [更新日誌](https://github.com/Typelin/pdf-bilingual-translator/blob/v1.1.3/CHANGELOG.md)
- **回報問題**：翻到排壞的頁面，歡迎到 [GitHub Issues](https://github.com/Typelin/pdf-bilingual-translator/issues) 附上頁碼和可公開的 PDF

接下來想做的是跨行儲存格合併翻譯，以及自選目標語言。
