# 02. `<head>` の意味・SEO・OGP・AI時代対策

## この章でわかること
- `template/index.html` の `<head>` に並んでいるタグの「1行ずつの意味」
- 検索エンジン・SNS・生成AIにサイト情報を正しく伝えるための最低限の設定
- 削ってよい行／絶対に削ってはいけない行の見分け方

---

## 結論（最低限ここだけ押さえればOK）

- **`<title>` と `description`**：検索結果の「看板」なので、すべてのページで固有の文章を書く。
- **`canonical` と `robots`**：重複ページ事故や「公開後に検索へ出ない事故（`noindex` 消し忘れ）」を防ぐ。
- **OGP（`og:*`）と画像**：LINE・X・Slack でURLが貼られたときの見た目（クリック率）を決める。
- **構造化データ（JSON-LD）と `robots.txt`**：検索エンジンと生成AIの双方に、組織・ページ構造を正確に伝える。

---

## 1. `<head>` の重要タグ解説（役割マップ）

### 絶対に削ってはいけない基本セット
| タグ | 役割 | 注意点 |
|---|---|---|
| `<meta charset="utf-8">` | 文字化け防止 | 必ず `<head>` の1行目に置く |
| `<meta name="viewport" content="width=device-width, initial-scale=1">` | スマホ表示の基準設定 | 拡大禁止（`maximum-scale=1`, `user-scalable=no`）はアクセシビリティ違反になるため書かない |
| `<title>` | ブラウザタブ・検索結果の見出し | 30文字前後で重要語を前方に。下層は「ページ名 \| サイト名」 |
| `<meta name="description" ...>` | 検索結果のスニペット候補 | 80〜120文字程度で、ページを読むメリットを簡潔に書く |
| `<link rel="canonical" ...>` | そのページの正規URLを宣言 | パラメータ付きURL（`?utm_source=...`）による重複評価を防ぐ。必ず `https://` の絶対URLで書く |

### 見た目・テーマ・読み込み速度に関わる設定
| タグ | 役割 | 不要なら削れる？ |
|---|---|---|
| `<meta name="color-scheme" content="light dark">` | ブラウザのスクロールバーや入力欄をライト/ダーク両対応にする | ライト専用なら `content="light"` に変更 |
| `<meta name="theme-color" ...>` | モバイルブラウザのアドレスバー背景色 | 任意（ブランド感を高めるので残すのがおすすめ） |
| `<link rel="preconnect" ...>` | Google Fonts など外部ドメインへの接続を先行確立 | 外部フォントを使わないならコメントのままでOK |
| `<script src="..." defer>` | HTML表示を止めずにJSを読み込む | JSを一切使わないサイトなら削除可 |

---

## 2. ファビコン＆アプリアイコン（2026年最小セット）

昔は20種類以上のサイズを用意していましたが、2026年現在は以下の **4種類＋マニフェスト** で十分です。

1. **`/favicon.ico`**（32×32px）：レガシー環境・一部クローラー向けの保険（`sizes="any"` を付けて Chrome が `.ico` を優先誤読するのを防ぐ）
2. **`/assets/img/icon.svg`**：モダンブラウザの主役。SVG 内に `@media (prefers-color-scheme: dark)` を書けばダークタブでも見やすい
3. **`/apple-touch-icon.png`**（180×180px）：iPhone / iPad のホーム画面追加用（透過ではなく背景色を塗るのがおすすめ）
4. **`site.webmanifest` ＋ `icon-192.png` / `icon-512.png` / `icon-512-maskable.png`**：Android ホーム画面追加・PWA基本対応

> **2026年の注意点**：`site.webmanifest` で `"purpose": "any maskable"` と1枚に兼用させるのは非推奨です。Android で丸く切り抜かれたときにロゴの端が欠けるため、`any` 用と余白を広めに取った `maskable` 用を分けます。

---

## 3. OGP（SNSシェアカード）で失敗しないコツ

X（旧Twitter）・Facebook・LINE・Slack・Discord のほとんどは **OGP タグ（`og:*`）を共通で参照** します。X 固有で残すのは `twitter:card`（と任意で `twitter:site`）だけで十分です。

### よくある失敗と対策
- **× 相対パスで書く**：`<meta property="og:image" content="./assets/img/ogp.jpg">` → SNS側が読み込めない
- **○ 必ず絶対URLで書く**：`<meta property="og:image" content="https://example.com/assets/img/ogp.jpg">`
- **推奨サイズ**：**1200 × 630px**（比率 1.91:1）、ファイル容量は軽量に（200KB前後目安、JPEG または PNG。SNSクローラー互換のため OGP だけは AVIF を避けるのが無難）
- **重要な文字は中央寄り（セーフエリア内）に配置**：LINE や正方形サムネイルで左右がトリミングされても読めるようにする

---

## 4. 構造化データ（JSON-LD）と AI 時代のクローラー制御

### 構造化データ（JSON-LD）
検索エンジンだけでなく、AI検索・回答エンジンが「誰が運営しているか」「どの記事か」「住所や営業時間はいくつか」を誤解なく読み取るための名刺です。
- 基本型は [template/index.html](../template/index.html) に組み込み済みです。
- 記事・店舗・FAQ・パンくずなどの応用例は [examples/structured-data/](../examples/structured-data/README.md) をそのままコピペして使えます。

### `robots.txt` と生成AIクローラー
[template/robots.txt](../template/robots.txt) には、通常の検索エンジンを許可しつつ、必要に応じて生成AI学習用クローラー（`GPTBot` / `ClaudeBot` / `Google-Extended` 等）をブロックするコメント例を入れています。
- **集客・認知を広げたいサイト**：まずはそのまま許可（デフォルト）で問題ありません。
- **有料コンテンツや独自作品を学習対象から外したい場合**：該当クローラーの `Disallow: /` をコメント解除します。

### `llms.txt` について（任意）
AI エージェント向けにサイト概要と主要ページ一覧を Markdown でまとめる `/llms.txt` という慣習も広がっています。ドキュメントサイトやサービスサイトでAIに正確に自社サービスを説明させたい場合は、ルートに簡潔な `llms.txt` を置くのも有効です（必須ではありません）。

---

- **前章**：[01. クイックスタート](./01-quickstart.md)
- **次章**：[03. 正しいHTML構造・画像最適化・アクセシビリティ](./03-html-and-a11y.md)
