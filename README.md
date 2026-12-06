# 小墨學院｜統一風格圖像 Agent

TAICA《生成式 AI：文字與圖像生成的原理與實務》第十二週作業：用一個 AI 專案，專門產生統一風格的海報、學習圖卡、封面等圖像。

| 海報 1200×1600 | 學習圖卡 1080×1080 | 封面 1600×900 |
| --- | --- | --- |
| ![海報](works/01_poster.png) | ![學習圖卡](works/02_card.png) | ![封面](works/03_cover.png) |

## 風格重點

- **色彩**：只用 5 色——奶油紙 `#F4EBDD`、墨藍 `#1F3A5F`、珊瑚橘 `#E8684A`、芥末黃 `#E9B949`、薄荷綠 `#7FB7A4`；不用漸層和陰影。
- **筆觸**：扁平色塊＋統一 4px 墨藍描邊、圓角，質感只用半色調圓點；裝飾只有星星、波浪線、圓點。
- **角色**：吉祥物「小墨」，墨藍螢幕臉機器人、星星天線、芥末黃身體、珊瑚橘圍巾，每張只換動作。
- **構圖**：左上標籤＋大標題＋色帶副標，右側小墨站在大圓色塊前，底部固定頁尾。

完整規則見 [`project-instructions.md`](project-instructions.md)，可直接貼進 Claude 專案（或 ChatGPT 專案、Gemini Gem）的指示欄位。

## 製作流程

照課堂講義「先想清楚我們要怎麼做」的三段式：

```
內容筆記 (notes)  →  版面稿（只有內容、沒有插圖）  →  成品 (png)
```

1. 把風格寫成專案指示（色碼、px、角色規格、構圖位置都寫成可檢查的規則）。
2. 每次只下「用途＋內容＋小墨的動作」，Agent 先回內容筆記，確認後出版面稿，再套風格輸出 SVG，最後轉成 PNG。
3. 風格跑掉時改專案指示，不只改單張圖。三次修正的紀錄如下。

| 跑掉的地方 | 補進指示的規則 |
| --- | --- |
| 小墨和大圓超出邊界被裁切 | 所有元素都要在 6% 留白線內 |
| 小墨壓到步驟卡片 | 角色區和資訊區不可重疊 |
| 角色放大後描邊變粗 | 不論縮放，描邊一律 4px |

三次指令原文與作品 2 的內容筆記見 [`prompts.md`](prompts.md)；作品 2 的版面稿見 [`works/02_card_layout.png`](works/02_card_layout.png)。

## 用程式重新產生圖片

`src/gen.py` 把同一套風格寫成共用元件（色票、小墨、頁尾、星星、波浪線），三張作品都呼叫同一組元件，所以風格不會跑掉。

```bash
cd src
python3 gen.py        # 產生 works/01~03 的 SVG
python3 layout.py     # 產生作品 2 的版面稿 SVG
cd ../works
for f in *.svg; do rsvg-convert "$f" -o "${f%.svg}.png"; done
```

需要 Python 3、`rsvg-convert`（librsvg）與思源黑體（Noto Sans CJK TC）。

## 檔案結構

```
project-instructions.md   專案指示（風格設定）全文
prompts.md                三次生成指令與內容筆記
src/gen.py                風格元件與三張作品
src/layout.py             作品 2 的版面稿
works/                    SVG 與 PNG 成品
```
