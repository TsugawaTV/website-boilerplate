# 01. クイックスタート：雛形から最初の1ページを作るまで

## この章でわかること
- ビルドツールや専門知識なしで、この雛形からサイト制作を始める手順
- 最初に触るべきファイルと、触らなくてよいファイルの切り分け
- ファイル名・URL設計とローカル確認のコツ

---

## 結論（最低限ここだけやれば動き出せます）

1. `template/` フォルダの中身だけを、新しいプロジェクト用フォルダにコピーする
2. テキストエディタで `{{...}}` のプレースホルダーを自分の情報に一括置換する
3. `assets/css/tokens.css` の色（`--color-brand` 等）を自社カラーに変える
4. `index.html` の `<main>` の中身を自分の文章に書き換え、ブラウザで開いて確認する

---

## 1. 準備するもの

- **テキストエディタ**：VS Code、Cursor、Windsurf などのコードエディタ（メモ帳ではなく、文字コード UTF-8・フォルダ一括置換が使えるもの）
- **モダンブラウザ**：Chrome / Safari / Edge / Firefox の最新版（確認用にスマホ実機もあるとベスト）

> Node.js や npm、ビルドツールのインストールは**一切不要**です。

---

## 2. ファイルをコピーして「本番フォルダ」を作る

このリポジトリは **「公開するファイル（`template/`）」** と **「参考書・実例（`docs/`・`examples/`）」** を分けています。

```text
my-website/               ← template/ の中身だけをここにコピーする
├── index.html
├── 404.html
├── site.webmanifest
├── robots.txt
├── sitemap.xml
├── humans.txt
└── assets/
    ├── css/
    ├── js/
    └── img/
```

- `template/server/` は公開先に合わせて**1種類だけ**選び、ルートへ配置したら `server/` フォルダ自体は削除します（詳しくは [template/server/README.md](../template/server/README.md)）。

---

## 3. 最初に書き換える場所の優先順位

| 優先度 | ファイル | やること |
|---|---|---|
| ★★★ 必須 | `index.html` | `{{SITE_NAME}}` 等の置換、`<main>` 内の見出し・本文の編集 |
| ★★★ 必須 | `assets/css/tokens.css` | ブランドカラー・文字色・フォントの調整 |
| ★★☆ 公開前 | `404.html`, `site.webmanifest`, `robots.txt`, `sitemap.xml` | `{{...}}` プレースホルダーの置換 |
| ★★☆ 公開前 | 画像・アイコン類 | `icon.svg`, `favicon.ico`, `apple-touch-icon.png`, `ogp.jpg` の差し替え |
| ★☆☆ 任意 | `assets/css/style.css`, `assets/js/main.js`, `humans.txt` | レイアウトや機能のカスタマイズ |

> **ポイント**：`assets/css/reset.css` は基本的に触らなくて大丈夫です。

---

## 4. 下層ページを増やすときのルール（URL設計）

Webサイトは「フォルダ＋`index.html`」でページを作ると、URL から `.html` が消えて美しくなります。

### 良い例（推奨）
```text
my-website/
├── index.html            → https://example.com/
├── about/
│   └── index.html        → https://example.com/about/
└── contact/
    └── index.html        → https://example.com/contact/
```

### 気をつけること
1. **ファイル名・フォルダ名は半角英小文字＋ハイフン（`-`）だけにする**
   - ○ `company-profile/`、`service-guide.jpg`
   - × `会社概要/`、`Service Guide.JPG`（日本語やスペース・大文字混在はリンク切れや文字化けの原因）
2. **下層ページでは CSS / JS / アイコンのパスを `/` 始まりにする**
   - トップページ（`index.html`）はローカルでも開けるよう `./assets/css/style.css` としていますが、`/about/index.html` のような下層ページでは `/assets/css/style.css`（ルート相対パス）にします。

---

## 5. ローカルでの確認方法

- **一番手軽な確認**：`index.html` をブラウザにドラッグ＆ドロップして開く
- **本番に近い確認（下層ページや `404.html` を見る場合）**：
  - VS Code 拡張機能「Live Server」を使う、またはターミナルでサイトフォルダを開いて以下を実行します。
  ```bash
  python3 -m http.server 8000
  ```
  ブラウザで `http://localhost:8000` を開くと、サーバー公開時と同じルート相対パス（`/assets/...`）で動作を確認できます。

---

- **次章**：[02. `<head>` の意味・SEO・OGP・AI時代対策](./02-head-seo-ai.md)
