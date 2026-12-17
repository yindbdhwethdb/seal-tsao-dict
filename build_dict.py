# -*- coding: utf-8 -*-
"""產生 seal_tsao_dict（篆 · 草成對 MDict 字典）。

同一來源：字集、倉頡碼與覆蓋統計取自配套網站 repo（yindbdhwethdb/tsao，
fork 自 sujmao/tsao）的字型檔與資料檔；本字典在 mikhailcai_tsao_dict v0.3
（草書單字型）基礎上加入崇羲篆體，左篆右草成對展示。

- 字集 = 兩字型漢字聯集；某字型未收時該側顯示「— 未收」，不以系統字型冒充
- 崇羲篆體為 CC BY-ND 3.0 TW：chongxi_seal.otf 按原樣封入 MDD，
  未轉檔、未子集化、未修改（解包後位元組與原檔一致）
- 草書 caoshu.ttf 同樣按原檔封入

用法（需 fonttools 與 mdict-utils）：
    python3 build_dict.py --site ../site
產出 dist/seal_tsao_dict.mdx / .mdd、dist/README.txt 與發行 zip，
並重寫本 repo 的 README.md。
"""
import argparse
import html as _html
import json
import os
import shutil
import subprocess
import sys
import zipfile

from fontTools.ttLib import TTFont

VERSION = "v1.1"
DATE_TAG = "261218"          # 2026-12-18
NAME = "seal_tsao_dict"
TITLE = f"{NAME} {VERSION}"
DESCRIPTION = (f"{NAME} {VERSION}｜單字查閱篆書（崇羲篆體，左）與草書（mikhailcai，右）"
               "成對字形；附字體來源、授權與各表覆蓋統計。")


def esc(s):
    return _html.escape(s, quote=True)


def is_cjk(cp):
    return (0x4E00 <= cp <= 0x9FFF or 0x3400 <= cp <= 0x4DBF
            or 0x20000 <= cp <= 0x2EBEF or 0xF900 <= cp <= 0xFAFF)


def hanzi_set(path):
    cmap = TTFont(path, lazy=True).getBestCmap()
    return {chr(cp) for cp in cmap if is_cjk(cp)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--site", default="../site",
                    help="配套網站 repo 路徑（字型、倉頡碼錶、coverage_stats.json）")
    ap.add_argument("--out", default="dist")
    args = ap.parse_args()
    site, out = args.site, args.out
    os.makedirs(os.path.join(out, "resources"), exist_ok=True)

    seal = hanzi_set(os.path.join(site, "chongxi_seal.otf"))
    tsao = hanzi_set(os.path.join(site, "草书.ttf"))
    union = seal | tsao
    both, seal_only, tsao_only = seal & tsao, seal - tsao, tsao - seal

    lines = open(os.path.join(site, "cangjie5.dict.yaml"), encoding="utf-8").read().splitlines()
    start = next(i + 1 for i, l in enumerate(lines) if l.strip() == "...")
    cj = {}
    for line in lines[start:]:
        p = line.split("\t")
        if len(p) >= 2 and len(p[0]) == 1 and p[0] not in cj:
            cj[p[0]] = p[1]

    cov = json.load(open(os.path.join(site, "coverage_stats.json"), encoding="utf-8"))

    def stat(s):
        in_cj = sum(1 for ch in s if ch in cj)
        return len(s), in_cj, len(s) - in_cj, in_cj / len(cj)

    s_n, s_cj, s_no, s_rate = stat(seal)
    t_n, t_cj, t_no, t_rate = stat(tsao)
    u_n, u_cj, u_no, u_rate = stat(union)

    def pct(r):
        return f"{r * 100:.2f}%"

    def cell(table, who):
        d = cov[table][who]
        return f"{d['covered']:,} / {d['total']:,}（{pct(d['rate'])}）"

    # ---------- README（Markdown / 純文字 / 字典內 HTML 共用數據）----------
    readme_md = f"""# seal_tsao_dict — 篆 · 草成對字典（MDict）

左**篆**、右**草**：輸入一個漢字，成對查閱篆體與草書字形。
字集為兩字型漢字**聯集 {u_n:,} 字**；某字型未收該字時，該側顯示「— 未收」，
不以系統字型冒充。

本字典在 `mikhailcai_tsao_dict v0.3`（草書單字型，17,183 字）基礎上加入
**崇羲篆體**，與配套網站同一來源、同一字集、同一左篆右草成對展示：
https://yindbdhwethdb.github.io/tsao/ （repo：https://github.com/yindbdhwethdb/tsao，
fork 自 https://github.com/sujmao/tsao）。

**本字典 repo：https://github.com/yindbdhwethdb/seal-tsao-dict**
（原始碼、更新紀錄與 Releases 下載均在此；字典內 README 詞條亦載明此址。）

![左篆右草成對展示範例](sample-pair.png)

## 下載與使用

至本 repo 的 **Releases** 下載 `{NAME}_{DATE_TAG}_{VERSION}.zip`，解壓後：

1. 將 `{NAME}.mdx` 與同名 `{NAME}.mdd` 放在同一資料夾。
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
| 字型收錄漢字（含擴展/相容） | **{s_n:,}** | **{t_n:,}** | **{u_n:,}** |
| 其中可對應倉頡五代碼 | {s_cj:,} | {t_cj:,} | {u_cj:,} |
| 字型有、碼表無碼（補遺） | {s_no} | {t_no} | {u_no} |
| 倉頡五代碼表單字總數 | {len(cj):,} | {len(cj):,} | {len(cj):,} |
| 碼表覆蓋率 | **{pct(s_rate)}** | **{pct(t_rate)}** | **{pct(u_rate)}** |

兩者皆收 {len(both):,} 字；僅篆體收 {len(seal_only):,} 字；僅草書收 {len(tsao_only):,} 字。

### 常用字表覆蓋率

| 常用字表 | 篆 · 崇羲篆體 | 草 · 草書 | 合併（聯集） |
|----------|------|------|------|
| 臺灣常用字（甲表 4808） | {cell('tw_common', 'seal')} | {cell('tw_common', 'tsao')} | {cell('tw_common', 'union')} |
| 臺灣次常用字（乙表 6334） | {cell('tw_less_common', 'seal')} | {cell('tw_less_common', 'tsao')} | {cell('tw_less_common', 'union')} |
| 香港常用字字形表（4762 條，含異體 4825 字） | {cell('hk_common', 'seal')} | {cell('hk_common', 'tsao')} | {cell('hk_common', 'union')} |

## 配套檔案

- `{NAME}.mdx` — {u_n:,} 個漢字詞條與 README 詞條（About／README／使用說明／使用说明）。
- `{NAME}.mdd` — 離線字體 `chongxi_seal.otf`（原檔未修改）、`caoshu.ttf`（原檔）、
  樣式 `style.css` 與可單獨閱讀的 `README.txt`。
- `build_dict.py` — 產生腳本（字集與統計取自配套網站 repo，見腳本說明）。

## 來源整理（草書）

- https://pptland.com/font/info/545
- https://www.maoken.com/freefonts/10811.html
- https://font.jz52.com/freefont/994.html

## 更新紀錄

- **v1.0（2026-12-17）** —— 首版：在 mikhailcai_tsao_dict v0.3 基礎上加入
  崇羲篆體，左篆右草成對，聯集 19,234 字，附覆蓋統計。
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
"""

    readme_txt = f"""{NAME} {VERSION}｜README / 使用說明
版本：{VERSION}

用途
輸入或查找一個漢字，左篆右草成對預覽字形：左為崇羲篆體，右為 mikhailcai 草書。
字集為兩字型漢字聯集 {u_n:,} 字；某字型未收該字時該側顯示「— 未收」，不以系統字型冒充。
篆在左半、草在右半，精確各占詞條寬度 50%、置中同高、永不堆疊；字形隨寬度流體縮放，附 Unicode 碼位、倉頡五代碼（如有）與收錄狀態。支援深色模式。
本字典 repo：https://github.com/yindbdhwethdb/seal-tsao-dict

使用方法
1. 將「{NAME}.mdx」與同名「{NAME}.mdd」放在同一資料夾。
2. 在支援 MDict/MDX/MDD 的字典程式中匯入 MDX；MDD 是配套離線字體和樣式資源，請與 MDX 一起保留。
3. 直接輸入一個漢字查找。也可搜尋「README」、「使用說明」或「使用说明」回到介紹頁。

字體與授權
左（篆）崇羲篆體（Chong Xi Small Seal，chongxi_seal.otf）：王心怡書寫，謝清俊、莊德明、季旭昇參與製作，中央研究院小學堂發布，小篆字形以《說文解字》為依據。授權 CC BY-ND 3.0 TW 及其後版本；本字典按原樣封入字型檔，未轉檔、未子集化、未作任何修改。
來源：https://xiaoxue.iis.sinica.edu.tw/chongxi/
授權：https://creativecommons.org/licenses/by-nd/3.0/tw/
右（草）草書（caoshu.ttf，原檔名 草书.ttf）：作者帳號 mikhailcai，模仿孫過庭狂草書風。百度貼吧原帖（2020-06-02）提到「17000多個字，涵蓋聊齋，四書五經，常見字」，提示「只支持繁體中文（輸入法裡設置繁體）」，並寫道：「可以隨意使用，我放棄版權。」
原帖：https://tieba.baidu.com/p/6720428489

收錄範圍
兩者皆收 {len(both):,} 字；僅篆體收 {len(seal_only):,} 字；僅草書收 {len(tsao_only):,} 字。
本字典在 mikhailcai_tsao_dict v0.3（草書單字型）基礎上加入崇羲篆體，與配套網站同一來源：
https://yindbdhwethdb.github.io/tsao/
本字典 repo（原始碼／更新紀錄／Releases）：https://github.com/yindbdhwethdb/seal-tsao-dict
v1.1（2026-12-18）現代化：篆草精確左右各半、容器查詢流體字級、深色模式；使用 Google／Chrome Modern Web Guidance skill（https://developer.chrome.com/docs/modern-web-guidance）。

覆蓋統計（漢字）
- 篆·崇羲篆體：收錄 {s_n:,} 字；可對應倉頡五代碼 {s_cj:,}，無碼 {s_no}；碼表覆蓋率 {pct(s_rate)}（碼表單字 {len(cj):,}）
- 草·草書：收錄 {t_n:,} 字；可對應倉頡五代碼 {t_cj:,}，無碼 {t_no}；碼表覆蓋率 {pct(t_rate)}
- 聯集：收錄 {u_n:,} 字；可對應倉頡五代碼 {u_cj:,}，無碼 {u_no}；碼表覆蓋率 {pct(u_rate)}
- 臺灣常用字甲表：篆 {cell('tw_common', 'seal')}；草 {cell('tw_common', 'tsao')}；聯集 {cell('tw_common', 'union')}
- 臺灣次常用字乙表：篆 {cell('tw_less_common', 'seal')}；草 {cell('tw_less_common', 'tsao')}；聯集 {cell('tw_less_common', 'union')}
- 香港常用字形表（含異體）：篆 {cell('hk_common', 'seal')}；草 {cell('hk_common', 'tsao')}；聯集 {cell('hk_common', 'union')}

配套檔案
{NAME}.mdx — {u_n:,} 個漢字詞條與本 README 詞條。
{NAME}.mdd — 離線字體 chongxi_seal.otf（原檔未修改）、caoshu.ttf（原檔）、樣式 style.css 與本 README.txt。
"""

    def table_rows():
        rows = [
            ("字型收錄漢字", f"{s_n:,}", f"{t_n:,}", f"{u_n:,}"),
            ("可對應倉頡五代碼", f"{s_cj:,}", f"{t_cj:,}", f"{u_cj:,}"),
            ("字型有、碼表無碼", f"{s_no}", f"{t_no}", f"{u_no}"),
            ("碼表覆蓋率", pct(s_rate), pct(t_rate), pct(u_rate)),
            ("臺灣常用字（甲表）", cell("tw_common", "seal"),
             cell("tw_common", "tsao"), cell("tw_common", "union")),
            ("臺灣次常用字（乙表）", cell("tw_less_common", "seal"),
             cell("tw_less_common", "tsao"), cell("tw_less_common", "union")),
            ("香港常用字形表（含異體）", cell("hk_common", "seal"),
             cell("hk_common", "tsao"), cell("hk_common", "union")),
        ]
        return "".join(
            f"<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>"
            for a, b, c, d in rows)

    readme_html = (
        '<link rel="stylesheet" type="text/css" href="/style.css">'
        '<section class="readme">'
        f"<h1>{NAME} {VERSION}｜README / 使用說明</h1>"
        '<p class="lead">輸入或查找一個漢字，<strong>左篆右草</strong>成對預覽字形：'
        "左為崇羲篆體，右為 mikhailcai 草書。字集為兩字型漢字聯集 "
        f"<strong>{u_n:,} 字</strong>；某字型未收該字時該側顯示「— 未收」，"
        "不以系統字型冒充。</p>"
        "<h2>使用方法</h2>"
        f"<ol><li>把「{NAME}.mdx」與同名「{NAME}.mdd」放在同一資料夾。</li>"
        "<li>在支援 MDict/MDX/MDD 的字典程式中匯入 MDX；MDD 是離線字體和樣式資源，"
        "請與 MDX 一起保留。</li>"
        "<li>直接輸入一個漢字查找。也可搜尋「README」、「使用說明」或「使用说明」"
        "回到本頁。</li></ol>"
        "<h2>字體與授權</h2>"
        "<p><strong>左（篆）崇羲篆體</strong>（Chong Xi Small Seal，"
        "<code>chongxi_seal.otf</code>）：王心怡書寫，謝清俊、莊德明、季旭昇參與製作，"
        "中央研究院小學堂發布，小篆字形以《說文解字》為依據。授權 "
        "<strong>CC BY-ND 3.0 TW 及其後版本</strong>；本字典按原樣封入字型檔，"
        "未轉檔、未子集化、未作任何修改。<br>"
        '<a href="https://xiaoxue.iis.sinica.edu.tw/chongxi/">中央研究院小學堂｜崇羲篆體</a>'
        "｜"
        '<a href="https://creativecommons.org/licenses/by-nd/3.0/tw/">CC BY-ND 3.0 TW</a></p>'
        "<p><strong>右（草）草書</strong>（<code>caoshu.ttf</code>，原檔名 草书.ttf）："
        "作者帳號 <strong>mikhailcai</strong>，模仿孫過庭狂草書風。百度貼吧原帖"
        "（2020-06-02）提到「17000多個字，涵蓋聊齋，四書五經，常見字」，提示"
        "「只支持繁體中文（輸入法裡設置繁體）」，並寫道：「可以隨意使用，我放棄版權。」<br>"
        '<a href="https://tieba.baidu.com/p/6720428489">作者原帖：自製草書字體，免費，無版權</a></p>'
        "<h2>收錄範圍</h2>"
        f"<p>兩者皆收 {len(both):,} 字；僅篆體收 {len(seal_only):,} 字；"
        f"僅草書收 {len(tsao_only):,} 字。本字典在 mikhailcai_tsao_dict v0.3"
        "（草書單字型）基礎上加入崇羲篆體，與配套網站同一來源："
        '<a href="https://yindbdhwethdb.github.io/tsao/">篆 · 草成對展示網站</a>。</p>'
        "<h2>覆蓋統計（漢字）</h2>"
        "<table><thead><tr><th>項目</th><th>篆 · 崇羲篆體</th><th>草 · 草書</th>"
        f"<th>聯集</th></tr></thead><tbody>{table_rows()}</tbody></table>"
        f"<p>倉頡五代碼表單字總數 {len(cj):,}。</p>"
        "<h2>本字典 repo 與更新</h2>"
        "<p>本字典 repo（原始碼、更新紀錄、Releases 下載）："
        '<a href="https://github.com/yindbdhwethdb/seal-tsao-dict">'
        "github.com/yindbdhwethdb/seal-tsao-dict</a>。"
        "v1.1（2026-12-18）現代化詞條版面：篆／草精確各占左右 50%、"
        "置中同高、永不堆疊，容器查詢流體字級，深色模式；"
        "使用 Google／Chrome Modern Web Guidance skill"
        "（developer.chrome.com/docs/modern-web-guidance）。</p>"
        "<h2>配套檔案</h2>"
        f"<ul><li><strong>{NAME}.mdx</strong>：{u_n:,} 個漢字詞條及本 README 詞條。</li>"
        f"<li><strong>{NAME}.mdd</strong>：離線字體 <code>chongxi_seal.otf</code>"
        "（原檔未修改）、<code>caoshu.ttf</code>（原檔）、<code>style.css</code> "
        "與可單獨閱讀的 <code>README.txt</code>。</li></ul>"
        "</section>"
    )

    # ---------- 詞條 ----------
    def entry_html(ch):
        if ch in seal:
            seal_fig = (f'<figure class="side side-seal" role="img" '
                        f'aria-label="左：篆體字形 {esc(ch)}">'
                        f'<div class="glyph seal" aria-hidden="true">{esc(ch)}</div>'
                        "<figcaption>篆 · 崇羲篆體</figcaption></figure>")
        else:
            seal_fig = ('<figure class="side side-seal" role="img" '
                        'aria-label="左：篆體未收">'
                        '<div class="glyph miss" aria-hidden="true">—</div>'
                        "<figcaption>篆 · 未收</figcaption></figure>")
        if ch in tsao:
            tsao_fig = (f'<figure class="side side-tsao" role="img" '
                        f'aria-label="右：草書字形 {esc(ch)}">'
                        f'<div class="glyph tsao" aria-hidden="true">{esc(ch)}</div>'
                        "<figcaption>草 · 草書</figcaption></figure>")
        else:
            tsao_fig = ('<figure class="side side-tsao" role="img" '
                        'aria-label="右：草書未收">'
                        '<div class="glyph miss" aria-hidden="true">—</div>'
                        "<figcaption>草 · 未收</figcaption></figure>")
        code = cj.get(ch)
        meta = f"Unicode：U+{ord(ch):04X}"
        meta += f"　｜　倉頡：{code}" if code else "　｜　倉頡：無碼（補遺）"
        meta += (f"　｜　篆{'✓' if ch in seal else '未收'}"
                 f" · 草{'✓' if ch in tsao else '未收'}　｜　查字：{esc(ch)}")
        return ('<link rel="stylesheet" type="text/css" href="/style.css">'
                f'<div class="entry"><div class="pair">{seal_fig}{tsao_fig}</div>'
                f'<p class="meta">{meta}</p>'
                '<p><a href="entry://README">README／使用說明</a></p></div>')

    entries_path = os.path.join(out, f"{NAME}.mdx.txt")
    with open(entries_path, "w", encoding="utf-8", newline="\n") as f:
        for key in ("About", "README", "使用說明", "使用说明"):
            f.write(f"{key}\n{readme_html}\n</>\n")
        for ch in sorted(union, key=ord):
            f.write(f"{ch}\n{entry_html(ch)}\n</>\n")

    with open(os.path.join(out, "title.html"), "w", encoding="utf-8") as f:
        f.write(TITLE + "\n")
    with open(os.path.join(out, "description.html"), "w", encoding="utf-8") as f:
        f.write(DESCRIPTION + "\n")

    # ---------- MDD 資源（字型原檔複製，不修改）----------
    res = os.path.join(out, "resources")
    shutil.copyfile(os.path.join(site, "chongxi_seal.otf"),
                    os.path.join(res, "chongxi_seal.otf"))
    shutil.copyfile(os.path.join(site, "草书.ttf"),
                    os.path.join(res, "caoshu.ttf"))
    with open(os.path.join(res, "README.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(readme_txt)
    with open(os.path.join(res, "style.css"), "w", encoding="utf-8", newline="\n") as f:
        f.write(CSS)

    with open("README.md", "w", encoding="utf-8", newline="\n") as f:
        f.write(readme_md)
    with open(os.path.join(out, "README.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(readme_md)
    with open(os.path.join(out, "README.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(readme_txt)

    # ---------- 打包 MDX / MDD（mdict-utils）----------
    mdict = shutil.which("mdict") or os.path.join(
        os.path.dirname(sys.executable), "mdict")
    subprocess.run([mdict, "-a", entries_path,
                    "--title", os.path.join(out, "title.html"),
                    "--description", os.path.join(out, "description.html"),
                    os.path.join(out, f"{NAME}.mdx")], check=True)
    subprocess.run([mdict, "-a", res,
                    "--title", os.path.join(out, "title.html"),
                    "--description", os.path.join(out, "description.html"),
                    os.path.join(out, f"{NAME}.mdd")], check=True)

    zip_name = f"{NAME}_{DATE_TAG}_{VERSION}.zip"
    zip_path = os.path.join(out, zip_name)
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for fn in (f"{NAME}.mdx", f"{NAME}.mdd", "README.md", "README.txt"):
            z.write(os.path.join(out, fn), f"{NAME}/{fn}")

    print(f"union={u_n} both={len(both)} seal_only={len(seal_only)} tsao_only={len(tsao_only)}")
    for fn in (f"{NAME}.mdx", f"{NAME}.mdd", zip_name):
        p = os.path.join(out, fn)
        print(f"{p}: {os.path.getsize(p):,} bytes")


CSS = """/* seal_tsao_dict v1.1 — modernised with Google/Chrome Modern Web Guidance
   (css-layout, responsive-design, card, typography, dark-mode,
   visually-stable-font-fallbacks). Every modern declaration is preceded by
   a fallback older MDict engines understand. */
@font-face {
  font-family: "ChongXiSeal";
  src: url("/chongxi_seal.otf") format("opentype");
  font-style: normal;
  font-weight: normal;
  font-display: swap;
}
@font-face {
  font-family: "CaoshuStudy";
  src: url("/caoshu.ttf") format("truetype");
  font-style: normal;
  font-weight: normal;
  font-display: swap;
}
:root {
  color-scheme: light dark;
  --ink: #222;
  --ink: light-dark(oklch(24% .02 75), oklch(92% .015 88));
  --muted: #666;
  --muted: light-dark(oklch(52% .03 80), oklch(72% .025 84));
  --miss: #bbb;
  --miss: light-dark(oklch(80% .03 88), oklch(42% .02 84));
  --line: #ddd;
  --line: light-dark(oklch(90% .025 88), oklch(34% .02 82));
  --accent: #b23a2e;
  --accent: light-dark(oklch(50% .16 30), oklch(72% .14 32));
  --th-bg: #f3f3f3;
  --th-bg: light-dark(oklch(96% .01 90), oklch(28% .014 80));
}
body {
  font-family: "Songti TC", "Noto Serif CJK TC", "PMingLiU", Georgia, serif;
  color: #222;
  color: var(--ink);
  line-height: 1.6;
}
/* Exact left/right: seal occupies the left half, cursive the right half,
   always — two equal tracks, never wrapping or stacking. */
.entry { max-width: 560px; container-type: inline-size; }
.pair {
  display: flex;              /* fallback for older MDict engines */
  display: grid;
  grid-template-columns: 1fr 1fr;
  width: 100%;
}
.pair figure.side {
  flex: 1 1 50%;              /* fallback equal halves */
  min-width: 0;
  margin: 0;
  padding: 0.2em 0.1em 0.4em;
  text-align: center;
  box-sizing: border-box;
}
.pair figure.side-tsao { border-left: 1px solid #ddd; border-left: 1px solid var(--line); }
.glyph {
  display: flex;
  align-items: center;
  justify-content: center;
  height: 1.3em;
  font-size: 100px;
  font-size: clamp(56px, 32cqi, 120px);
  line-height: 1.3;
  font-size-adjust: from-font;
}
.glyph.seal { font-family: "ChongXiSeal", serif; }
.glyph.tsao { font-family: "CaoshuStudy", serif; }
.glyph.miss { color: #bbb; color: var(--miss); font-size: 64px;
  font-size: clamp(40px, 20cqi, 72px); }
.pair figcaption { color: #666; color: var(--muted); font-size: 0.92em; }
.meta { color: #666; color: var(--muted); font-size: 0.92em; text-wrap: pretty; }
a { color: #b23a2e; color: var(--accent); }
a:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
.readme { max-width: 48em; }
.readme h1 { line-height: 1.25; text-wrap: balance; }
.readme h2 { margin-top: 1.3em; font-size: 1.12em; }
.readme p, .readme li { text-wrap: pretty; }
.readme table { border-collapse: collapse; width: 100%; font-size: 0.94em; }
.readme th, .readme td {
  border: 1px solid #bbb; border: 1px solid var(--line);
  padding: 0.35em 0.45em; text-align: left;
}
.readme th { background: #f3f3f3; background: var(--th-bg); }
.lead { font-size: 1.08em; }
@media (prefers-color-scheme: dark) {
  body { color: #eee; color: var(--ink); }
  .pair figcaption, .meta { color: #aaa; color: var(--muted); }
  .glyph.miss { color: #555; color: var(--miss); }
  .readme th { background: #333; background: var(--th-bg); }
  .readme th, .readme td { border-color: #555; border-color: var(--line); }
  .pair figure.side-tsao { border-left-color: #444; border-left-color: var(--line); }
}
@media (forced-colors: active) {
  .pair figure.side-tsao { border-left-color: CanvasText; }
  .glyph.miss, .pair figcaption, .meta { color: CanvasText; }
}
@media (max-width: 480px) {
  .glyph { font-size: 72px; font-size: clamp(48px, 32cqi, 88px); }
  .glyph.miss { font-size: 48px; font-size: clamp(32px, 20cqi, 56px); }
}
"""

if __name__ == "__main__":
    main()
