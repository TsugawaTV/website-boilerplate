# 実践ページ実例（`examples/pages/`）

`template/` の基本スタイル（`reset.css`・`tokens.css`・`style.css`）をそのまま土台にしつつ、商用サイトで特に出番の多いページ構成を実例化したサンプル集です。

## 収録サンプル

| ファイル | 想定用途 | 学べる 2026 年の設計ポイント |
|---|---|---|
| [article.html](./article.html) | ブログ・コラム・お知らせ記事 | `og:type="article"`、`Article`＋`BreadcrumbList` JSON-LD、パンくず `<nav>`、`<article>`・`<time datetime>`・`<figure>`・`<aside>`、読みやすい1カラム設計 |
| [landing-page.html](./landing-page.html) | サービス紹介・LP・商品ページ | 3ステップ導入フロー、料金プラン比較、**ネイティブ HTML `<dialog>` モーダル**、アクセシブルな問い合わせフォーム（`<label>`・`autocomplete`） |

## 使い方

1. ブラウザで `article.html` や `landing-page.html` をそのまま開くと、レイアウトと動作（モバイルメニュー・FAQ・`<dialog>` モーダル等）を確認できます。
2. 自分のサイトに流用する際は、`<link rel="stylesheet" href="../../template/assets/css/...">` のパスを自分のサイト構成（例：`/assets/css/...`）に書き換えて使用してください。
3. 各ページ固有の追加 CSS は `@layer components { ... }` 内に書いてあるため、そのまま `assets/css/style.css` に移しても優先順位が崩れません。
