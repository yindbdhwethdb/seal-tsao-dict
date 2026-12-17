# seal_tsao_dict — 篆 · 草成對字典（MDict）

左**篆**、右**草**：輸入一個漢字，成對查閱篆體與草書字形。
字集為兩字型漢字**聯集 19,234 字**；某字型未收該字時，該側顯示「— 未收」，
不以系統字型冒充。

本字典在 `mikhailcai_tsao_dict v0.3`（草書單字型，17,183 字）基礎上加入
**崇羲篆體**，與配套網站同一來源、同一字集、同一左篆右草成對展示：
https://yindbdhwethdb.github.io/tsao/ （repo：https://github.com/yindbdhwethdb/tsao，
fork 自 https://github.com/sujmao/tsao）。

**本字典 repo：https://github.com/yindbdhwethdb/seal-tsao-dict**
（原始碼、更新紀錄與 Releases 下載均在此；字典內 README 詞條亦載明此址。）

![左篆右草成對展示範例](sample-pair.png)

## 下載與使用

至本 repo 的 **Releases** 下載 `seal_tsao_dict_261218_v1.2.zip`，解壓後：

1. 將 `seal_tsao_dict.mdx` 與同名 `seal_tsao_dict.mdd` 放在同一資料夾。
2. 在支援 MDict/MDX/MDD 的字典程式中匯入 MDX；MDD 是配套離線字體與樣式資源，
   請與 MDX 一起保留。
3. 直接輸入一個漢字查找。也可搜尋「README」、「使用說明」或「使用说明」回到介紹頁。

每字**篆在左半、草在右半，精確各占詞條寬度 50%**、字形置中、同高對齊，
永不上下堆疊；字形大小隨詞條寬度流體縮放（約 56–120px），並附 Unicode 碼位、
倉頡五代碼（如有）與兩字型收錄狀態。支援深色模式。

## 字體

- 左（篆）：**崇羲篆體**（Chong Xi Small Seal，`chongxi_seal.otf`），王心怡書寫，
  謝清俊、莊德明、季旭昇參與製作，中央研究院小學堂發布，小篆字形以《說文解字》為依據。
  授權 **CC BY-ND 3.0 TW 及其後版本**；本字典按原樣封入字型檔，
  **未轉檔、未子集化、未作任何修改**（自 MDD 解包後位元組與原檔一致）。
  來源：https://xiaoxue.iis.sinica.edu.tw/chongxi/
  授權：https://creativecommons.org/licenses/by-nd/3.0/tw/
- 右（草）：**草書**（`caoshu.ttf`，原檔名 草书.ttf），作者帳號 **mikhailcai**，
  模仿**孫過庭**狂草書風。百度貼吧原帖（2020-06-02）提到字體有「17000多個字，
  涵蓋聊齋，四書五經，常見字」，提示「只支持繁體中文（輸入法裡設置繁體）」，
  並寫道：「可以隨意使用，我放棄版權。」
  原帖：https://tieba.baidu.com/p/6720428489
- 排序／查字輔助：倉頡五代單字碼表（GPL，見配套網站 repo）。

字形呈現是一種字形參考，不等於唯一或標準寫法。若畫面退回系統字體，
請確認 MDD 與 MDX 同時匯入，並使用支援 MDD 自訂字體資源的 MDict 相容程式。

## 覆蓋率（漢字）

| 項目 | 篆 · 崇羲篆體 | 草 · 草書 | 合併（聯集） |
|------|------|------|------|
| 字型收錄漢字（含擴展/相容） | **11,603** | **17,183** | **19,234** |
| 其中可對應倉頡五代碼 | 11,603 | 17,175 | 19,226 |
| 字型有、碼表無碼（補遺） | 0 | 8 | 8 |
| 倉頡五代碼表單字總數 | 75,208 | 75,208 | 75,208 |
| 碼表覆蓋率 | **15.43%** | **22.84%** | **25.56%** |

兩者皆收 9,552 字；僅篆體收 2,051 字；僅草書收 7,631 字。

### 常用字表覆蓋率

| 常用字表 | 篆 · 崇羲篆體 | 草 · 草書 | 合併（聯集） |
|----------|------|------|------|
| 臺灣常用字（甲表 4808） | 4,808 / 4,808（100.00%） | 4,798 / 4,808（99.79%） | 4,808 / 4,808（100.00%） |
| 臺灣次常用字（乙表 6334） | 3,440 / 6,334（54.31%） | 6,114 / 6,334（96.53%） | 6,139 / 6,334（96.92%） |
| 香港常用字字形表（4762 條，含異體 4825 字） | 4,746 / 4,825（98.36%） | 4,802 / 4,825（99.52%） | 4,808 / 4,825（99.65%） |

## 配套檔案

- `seal_tsao_dict.mdx` — 19,234 個漢字詞條與 README 詞條（About／README／使用說明／使用说明）。
- `seal_tsao_dict.mdd` — 離線字體 `chongxi_seal.otf`（原檔未修改）、`caoshu.ttf`（原檔）、
  樣式 `style.css` 與可單獨閱讀的 `README.txt`。
- `build_dict.py` — 產生腳本（字集與統計取自配套網站 repo，見腳本說明）。

## 來源整理（草書）

- https://pptland.com/font/info/545
- https://www.maoken.com/freefonts/10811.html
- https://font.jz52.com/freefont/994.html

## 更新紀錄

- **v1.0（2026-12-17）** —— 首版：在 mikhailcai_tsao_dict v0.3 基礎上加入
  崇羲篆體，左篆右草成對，聯集 19,234 字，附覆蓋統計。
- **v1.2（2026-12-18）** —— **GoldenDict 專門優化**：經典版 GoldenDict
  （https://github.com/goldendict/goldendict，Qt WebKit 引擎）不支援
  grid／容器查詢／clamp／light-dark，v1.1 在其中幾乎看不出變化。
  v1.2 詞條改為**表格＋行內樣式**（篆左半、草右半精確各 50%，任何引擎
  都成立），左右半底色區分（篆米色／草淡綠）＋卡片邊框；`@font-face`
  改相對路徑並加 `local()` 本機字型名（崇羲篆體／草書），配合
  GoldenDict 的 `bres://` 資源改寫；關鍵顏色改純 hex，現代增強
  （流體字級、深色）以 `@supports`／媒體查詢疊加，不影響舊引擎。
  GoldenDict 使用：以新版 `.mdx`＋`.mdd` **同時**取代舊檔後，
  在 GoldenDict 重新掃描字典（Edit → Dictionaries → Rescan），
  否則可能沿用舊索引看不出變化。
- **v1.1（2026-12-18）** —— 現代化詞條版面（Modern Web Guidance）：
  篆／草精確各占左右 50%（CSS grid 雙等欄，舊 MDict 引擎以 flex 等分
  兜底）、字形置中同高、永不換行堆疊；容器查詢流體字級
  （`clamp()` + `cqi`，舊引擎退回固定字級）；深色模式
  （`color-scheme`／`light-dark()`，附媒體查詢兜底）；
  `font-display: swap`、`font-size-adjust: from-font`；
  README 載明本 repo 位址。

## 使用的 Google skill：Modern Web Guidance

本站與本字典 2026-12-18 的現代化升級使用 Chrome for Developers 的
**Modern Web Guidance** agent skill（Google／Chrome 官方）：

- 文件：https://developer.chrome.com/docs/modern-web-guidance
- 原始碼：https://github.com/GoogleChrome/modern-web-guidance
- 用法：`npx -y modern-web-guidance@latest search "<use case>"` 搜尋指南，
  `npx -y modern-web-guidance@latest retrieve "<guide-id>"` 取得指南全文；
  執行時以 `DISABLE_TELEMETRY=1` 關閉遙測，skill 版本 `2026_12_03-43a3eefc`。
- 本字典檢索並落實的指南：`css-layout`、`responsive-design`、`card`、
  `typography`、`dark-mode`、`visually-stable-font-fallbacks`。
  MDict 引擎相容性優先：現代 CSS 均附舊引擎兜底宣告。
