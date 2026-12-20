# 構造化データ（JSON-LD）実例集

検索エンジン（Google / Bing 等）や生成AIに「このサイトは何者で、このページは何のページか」を正確に伝えるための **JSON-LD テンプレート集** です。

## 使い方（コピペ手順）

1. 目的に合う `.json` ファイルを開き、中身をコピーします。
2. 対象ページの `<head>...</head>` 内に以下のように貼り付け、`{{...}}` やサンプル値を自分の情報に書き換えます。

```html
<script type="application/ld+json">
  <!-- ここに .json ファイルの中身をそのまま貼り付ける -->
</script>
```

3. 公開前後に以下の公式ツールで文法エラーがないか検証します：
   - **Google リッチリザルト テスト**: https://search.google.com/test/rich-results
   - **Schema Markup Validator**: https://validator.schema.org/

## 収録テンプレート一覧

| ファイル名 | 用途 | 主な `@type` |
|---|---|---|
| [01-website-organization-tsugawa-tv.json](./01-website-organization-tsugawa-tv.json) | コーポレート・クリエイターサイトの基本構成（`Tsugawa.TV` の具体実例） | `WebSite`, `Organization`, `Person`, `WebPage` |
| [02-article.json](./02-article.json) | ブログ記事・お知らせ・コラムページ | `Article`, `BreadcrumbList` |
| [03-local-business.json](./03-local-business.json) | 実店舗・クリニック・サロン・教室など | `LocalBusiness`, `PostalAddress`, `OpeningHoursSpecification` |
| [04-faq-page.json](./04-faq-page.json) | よくある質問ページ（AI検索・構造理解にも有効） | `FAQPage`, `Question`, `Answer` |
| [05-breadcrumb.json](./05-breadcrumb.json) | 下層ページ共通のパンくずリスト単体 | `BreadcrumbList` |

## 2026年の運用ポイント

- **`@graph` と `@id` で関係をつなぐ**：バラバラに書くより、`#website`・`#organization`・`#webpage` を `@id` で紐づけると機械可読性が高まります。
- **画面に表示されている情報だけを書く**：ページ本文に書かれていない営業時間やFAQを JSON-LD にだけ書くと、検索エンジンのガイドライン違反になります。
- **末尾カンマに注意**：JSON は配列やオブジェクトの最後の要素の後ろに `,`（カンマ）があると構文エラーになります。必ずバリデータで確認してください。
- **`FAQPage` について**：Google 検索のFAQリッチリザルト表示対象は近年限定されていますが、AI検索やページ内容の機械理解の観点では現在も有用なマークアップです。
