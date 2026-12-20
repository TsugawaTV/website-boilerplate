# 04. CSS設計・デザイントークン・ダークモード

## この章でわかること
- `tokens.css` を数行書き換えるだけでブランドサイトらしく仕上げる方法
- 2026年のCSS標準 `@layer`（カスケードレイヤー）がなぜ「崩れにくさ」につながるのか
- レスポンシブ・日本語タイポグラフィ・ダークモードの扱い方

---

## 結論（最低限ここだけ押さえればOK）

1. 色・フォント・余白の基準値はすべて [template/assets/css/tokens.css](../template/assets/css/tokens.css) に集約してある。
2. スタイルを追加するときは、数字やカラーコードを直書きせず `var(--color-brand)` や `var(--space-lg)` を参照する。
3. 自分の独自スタイルを足すときは `@layer components { ... }` やレイヤー外（最優先）に書けば、リセットや基本設定と喧嘩しない。

---

## 1. なぜ3つの CSS ファイルに分けているのか

| ファイル | 役割 | 編集頻度 |
|---|---|---|
| [reset.css](../template/assets/css/reset.css) | ブラウザ間の初期差を均す土台＋`@layer` の順序宣言 | ほぼ触らない |
| [tokens.css](../template/assets/css/tokens.css) | ブランドカラー・フォント・余白・ダークモードの定義 | **最初に必ず調整する** |
| [style.css](../template/assets/css/style.css) | レイアウト・ヘッダー・ボタン・カード等の見た目 | ページ作りに合わせて育てる |

### `@layer`（カスケードレイヤー）の仕組み
`reset.css` の先頭にある次の1行が、CSS 全体の優先順位（右に行くほど強い）を固定しています。

```css
@layer reset, tokens, base, layout, components, utilities;
```

昔の CSS では「書いた順番」や「セレクタの複雑さ（`#header .nav ul li a`）」で意図せずスタイルが負けてしまい、つい `!important` を乱用して破綻するのが定番でした。
`@layer` を使うと、**`components` の中身は常に `base` や `reset` に勝つ** ため、非エンジニアが後から書き足しても崩れにくい設計になります。

---

## 2. 3分でブランドカラーに変える手順

`template/assets/css/tokens.css` の色変数を書き換えるだけで、ボタン・リンク・フォーカス枠・アクセント背景が一斉に変わります。

```css
:root {
  --color-brand: #0f766e;        /* 例：落ち着いたティールグリーン */
  --color-brand-hover: #115e59;  /* ホバー時に少し濃くする */
  --color-brand-subtle: #f0fdfa; /* 薄い背景・コード枠用 */
}
```

> **配色のコツ**：メインのブランドカラー（`--color-brand`）は、白文字（`#ffffff`）を乗せたときに十分読める濃さにしておくと、ボタンの視認性が保てます。

---

## 3. 日本語サイトが読みやすくなるタイポグラフィの基準

本テンプレートの初期値は、日本語の読みやすさを基準に調整しています。

- **本文サイズ**：`1rem`（16px 相当）。小さすぎる 12〜13px の本文はスマホで読みづらいため避ける。
- **行間（`line-height`）**：本文は `1.75`（広め）、見出しは `1.25`（詰め気味）。
- **1行の文字数**：読み物コンテナ `.container--narrow`（最大 `48rem`）を使うと、PC の広い画面でも 1行が 40〜45文字程度に収まり、目が疲れにくくなります。
- **見出しの折り返し**：`reset.css` に `text-wrap: balance;` を入れているため、見出しの最後の行に1文字だけ取り残される現象が軽減されます。
- **流体タイポグラフィ（`clamp()`）**：
  ```css
  --text-3xl: clamp(2rem, 1.5rem + 2.2vw, 3rem);
  ```
  スマホでは `2rem`、PC では最大 `3rem` まで画面幅に応じて滑らかに変化するため、画面サイズごとの細かいメディアクエリを大量に書く必要がありません。

---

## 4. レスポンシブ設計の考え方

`style.css` の `.grid` は、メディアクエリなしでカード列数が自動調整されます。

```css
.grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(min(100%, 18rem), 1fr));
  gap: var(--space-lg);
}
```

- 画面が広ければ3列、中くらいなら2列、スマホなら自動で1列になります。
- コンポーネント自身の幅に応じてレイアウトを変えたい場合は、2026年標準の **Container Queries（`container-type: inline-size;` + `@container`）** を併用すると、サイドバーでもメイン領域でも壊れない部品が作れます。

---

## 5. ダークモードへの向き合い方

本テンプレートは OS 設定に自動追従するライト／ダーク両対応になっていますが、**ブランドや案件によっては「ライトモード専用」にする判断もまったく問題ありません**。

### ライトモード専用にしたい場合（2か所だけ変更）
1. `index.html`（および `404.html`）の `<meta name="color-scheme" content="light dark">` を `content="light"` に変え、`dark` 用の `theme-color` を削除する。
2. `tokens.css` 内の `@media (prefers-color-scheme: dark) { ... }` ブロックを削除する。

---

- **前章**：[03. 正しいHTML構造・画像最適化・アクセシビリティ](./03-html-and-a11y.md)
- **次章**：[05. 表示速度（Core Web Vitals）とセキュリティの基礎](./05-performance-security.md)
