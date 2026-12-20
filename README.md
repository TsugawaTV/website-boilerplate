# website-boilerplate（HTML5 Boilerplate 2026年版・参考書兼用）

Webアプリケーションではなく、**「優良なWebサイト」**（コーポレートサイト・LP・ポートフォリオ・店舗サイト・メディアなど）を素早く・正しく構築するための **2026年版スターターテンプレート ＆ 実践参考書** です。

非エンジニアでも、この雛形をコピーして順を追って書き換えるだけで、**SEO・アクセシビリティ・表示速度・SNSシェア（OGP）・セキュリティ** の基本を押さえた商用品質のサイトを立ち上げられることを目指しています。

---

## Webサイト構築の参考書（`docs/`）— まずはここから

非エンジニアでも「なぜこのコードを書くのか」を理解しながら商用品質のサイトを作れるよう、章立てでまとめています。

1. [01. クイックスタート：雛形から最初の1ページを作るまで](./docs/01-quickstart.md)
2. [02. `<head>` の意味・SEO・OGP・AI時代対策](./docs/02-head-seo-ai.md)
3. [03. 正しいHTML構造・画像最適化・アクセシビリティ](./docs/03-html-and-a11y.md)
4. [04. CSS設計・デザイントークン・ダークモード](./docs/04-css-design-system.md)
5. [05. 表示速度（Core Web Vitals）とセキュリティの基礎](./docs/05-performance-security.md)
6. [06. 公開先の選び方・ドメイン・計測・法務の基本](./docs/06-hosting-and-ops.md)
7. [商用公開・納品前の最終チェックリスト](./docs/checklist.md)

### すぐ使える雛形 ＆ 実践サンプル
- **本番用スターター雛形**：[`template/`](./template/)（[ホスティング別サーバー設定](./template/server/README.md)）
- **ページ構成サンプル**：[記事ページ](./examples/pages/article.html) / [LP・サービス紹介](./examples/pages/landing-page.html)（[解説](./examples/pages/README.md)）
- **構造化データ（JSON-LD）コピペ集**：[examples/structured-data/README.md](./examples/structured-data/README.md)

---

## このリポジトリの設計方針

1. **ビルドツール不要・依存ゼロ（Zero Build / Zero Dependency）**
   - Node.js やフレームワークを前提とせず、素の HTML・CSS・最小限の JavaScript だけで動作します。
   - `template/` フォルダをコピーしてエディタで書き換えるだけで、そのまま公開できます。
2. **2026年の Web 標準（Baseline）を標準装備**
   - CSS `@layer`、CSS 変数（デザイントークン）、`clamp()` レスポンシブ、`color-scheme`（ライト／ダーク自動対応）、`:focus-visible`、ネイティブ `<details name="...">` アコーディオン、MPA View Transitions（`@view-transition`）、JSON-LD 構造化データ（`@graph`）などを最初から組み込んでいます。
3. **「動く雛形」と「参考書」の分離**
   - 本番にアップロードすべきファイルは `template/` に集約しています。
   - 解説や実例集を別フォルダに分けることで、不要なファイルを本番サーバーへ誤って公開する事故を防ぎます。

---

## 5分で始めるクイックスタート

### 1. テンプレートをコピーする
GitHub 右上の **「Use this template」** ボタンから新しいリポジトリを作成するか、ZIP ダウンロードして `template/` フォルダの中身を自分のサイト用フォルダに丸ごとコピーします。

### 2. プレースホルダーを一括置換する
エディタの「フォルダ内検索・置換」機能で、以下の `{{...}}` を自分のサイト情報に書き換えます。

| プレースホルダー | 記入例 | 説明 |
|---|---|---|
| `{{SITE_NAME}}` | `Tsugawa.TV` | サイト名・ブランド名 |
| `{{SITE_SHORT_NAME}}` | `Tsugawa.TV` | ホーム画面追加時の短縮名（12文字以内推奨） |
| `{{SITE_URL}}` | `https://example.com` | サイトのルートURL（**末尾スラッシュなし**） |
| `{{PAGE_TITLE}}` | `ホーム` | ページ固有のタイトル |
| `{{PAGE_DESCRIPTION}}` | `Webサイト制作とデザインのスタジオです。` | ページの説明文（80〜120文字目安） |
| `{{PAGE_URL}}` | `https://example.com/` | そのページの正規URL（canonical / og:url） |
| `{{AUTHOR_NAME}}` | `山田 太郎` | 制作者・運営者名 |
| `{{ORGANIZATION_NAME}}` | `株式会社サンプル` | 運営組織・屋号・個人事業主名 |
| `{{ORGANIZATION_DESCRIPTION}}` | `Webサイト制作・デザイン事業` | 組織の簡潔な説明（JSON-LD用） |
| `{{OGP_IMAGE_ALT}}` | `サンプルサイトのメインビジュアル` | OGP画像の代替テキスト |
| `{{CONTACT_EMAIL}}` | `hello@example.com` | 問い合わせ先メールアドレス |
| `{{START_YEAR}}` | `2026` | サイト開設年（コピーライト表記用） |
| `{{LASTMOD_DATE}}` | `2026-12-20` | 最終更新日（`YYYY-MM-DD` 形式） |
| `{{X_USERNAME}}` | `example_jp` | X（Twitter）ID（任意・コメント解除時のみ） |

### 3. ブランドカラーとフォントを変える
`template/assets/css/tokens.css` を開き、`--color-brand` や `--font-sans` などを変更するだけで、サイト全体の見た目が統一感を持って切り替わります。

### 4. 画像・アイコンを差し替える
公開前に以下の実画像を差し替え・追加します：
- `assets/img/icon.svg`（SVGファビコン）
- `/favicon.ico`（32×32px、レガシー環境向けの保険）
- `/apple-touch-icon.png`（180×180px、iPhone/iPadホーム画面用）
- `/icon-192.png`・`/icon-512.png`・`/icon-512-maskable.png`（`site.webmanifest` 用）
- `/assets/img/ogp.jpg`（1200×630px、SNSシェア用画像）

### 5. 公開先に合うサーバー設定を選ぶ
`template/server/README.md` を参照し、公開先のホスティング環境（レンタルサーバー / Cloudflare Pages / Netlify / Vercel）に合う設定ファイルだけをルートへ配置します。

### 6. ブラウザで確認する
`template/index.html` をブラウザで開くだけでレイアウトと動作を確認できます（下層ページや `404.html` のルート相対パスを確認する場合は、簡易ローカルサーバーやホスティングのプレビュー環境を利用してください）。

---

## ファイル構成と役割

```text
.
├── README.md                        # このファイル（全体ガイド・クイックスタート）
├── template/                        # ★ そのまま本番に使えるWebサイト雛形
│   ├── index.html                   # 2026年版ベースHTML（SEO・OGP・JSON-LD・a11y対応）
│   ├── 404.html                     # 404エラーページ雛形（ルート相対パス・noindex設定済み）
│   ├── site.webmanifest             # PWA / ホーム画面追加用マニフェスト（any/maskable分離）
│   ├── robots.txt                   # 検索エンジン & AIクローラー制御テンプレート
│   ├── sitemap.xml                  # 最小サイトマップ雛形
│   ├── humans.txt                   # 制作者クレジット雛形
│   ├── assets/
│   │   ├── css/
│   │   │   ├── reset.css            # @layer 宣言 + 2026年版モダンCSSリセット
│   │   │   ├── tokens.css           # 色・フォント・余白・ダークモードのデザイントークン
│   │   │   └── style.css            # レイアウト・UI部品・View Transitions・印刷対応
│   │   ├── js/
│   │   │   └── main.js              # 依存ゼロの最小JS（年号更新・アクセシブルメニュー開閉）
│   │   └── img/
│   │       └── icon.svg             # ライト／ダーク自動対応SVGファビコン（差し替え用）
│   └── server/                      # ホスティング別サーバー設定（使う環境分だけルートへ配置）
│       ├── README.md                # ホスティング先ごとの対応表と注意点
│       ├── apache.htaccess          # 2026年版クリーン .htaccess（レンタルサーバー向け）
│       ├── _headers                 # Cloudflare Pages / Netlify 向けセキュリティ＆キャッシュ設定
│       ├── _redirects               # Cloudflare Pages / Netlify 向けリダイレクト設定例
│       └── vercel.json              # Vercel 向け設定（cleanUrls・セキュリティ・キャッシュ）
├── examples/                        # 実践サンプル集
│   ├── pages/                       # 記事ページ・LPの実践HTMLサンプル
│   └── structured-data/             # 用途別 JSON-LD コピペ集（Organization / Article / LocalBusiness / FAQ / パンくず）
├── docs/                            # ★ 非エンジニア＆個人向け「Webサイト構築の参考書」
│   ├── 01-quickstart.md             # 雛形のコピー〜最初の1ページ作成手順
│   ├── 02-head-seo-ai.md            # <head>の意味・SEO・OGP・構造化データ・AI対策
│   ├── 03-html-and-a11y.md          # セマンティックHTML・画像最適化・アクセシビリティ
│   ├── 04-css-design-system.md      # デザイントークン・@layer・タイポグラフィ・ダークモード
│   ├── 05-performance-security.md   # Core Web Vitals・軽量化・セキュリティヘッダ
│   ├── 06-hosting-and-ops.md        # 公開先の選び方・フォーム・計測・法務ページ
│   └── checklist.md                 # 商用公開・納品前の最終チェックリスト
├── scripts/
│   └── validate.py                  # HTML・JSON・XML・JS・Markdownリンクの依存ゼロ検証スクリプト
└── .github/workflows/
    └── validate.yml                 # Push / PR 時の自動品質チェック（GitHub Actions）
```

---

## 品質チェック（ローカル＆CI）

リポジトリ内の HTML 基本構造・JSON-LD・XML・JS 構文・ドキュメント内リンク切れは、依存パッケージなしで一括検証できます（GitHub への Push / PR 時にも自動実行されます）。

```bash
python3 scripts/validate.py
```

---

## 整備ロードマップ

- [x] **Phase 1: コア雛形の完成（MVP）** — `template/` 一式と `README.md` クイックスタートの整備
- [x] **Phase 2: サーバー設定の近代化 ＆ 構造化データ集** — `.htaccess` の2026年版刷新、静的ホスティング設定（`_headers` / `_redirects` / `vercel.json`）、`examples/structured-data/` 整備
- [x] **Phase 3: 非エンジニア向け「参考書」執筆** — `docs/` 各章（`<head>`・SEO・HTML・CSS・表示速度・セキュリティ・公開手順）＆ 公開前チェックリスト
- [x] **Phase 4: 実践サンプル ＆ 運用整備** — LP・記事ページ実例（`examples/pages/`）、HTML・JSON・リンク品質チェック自動化（`scripts/validate.py` + GitHub Actions）
