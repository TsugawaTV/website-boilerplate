/**
 * 2026年版 Webサイト基本テンプレート — 最小限の JavaScript
 *
 * 方針:
 * - 外部ライブラリ依存ゼロ（Vanilla JS）
 * - CSS や HTML 標準機能で実現できること（アコーディオン、スムーススクロール等）は JS で書かない
 * - HTML 読み込みを妨げないよう <script src="..." defer> で読み込む
 */
(() => {
  'use strict';

  /**
   * 1. フッターのコピーライト年号を現在の西暦に自動更新
   * - innerHTML ではなく安全な textContent を使用
   */
  const initCurrentYear = () => {
    const year = String(new Date().getFullYear());
    document.querySelectorAll('[data-current-year]').forEach((el) => {
      el.textContent = year;
    });
  };

  /**
   * 2. モバイルナビゲーションのアクセシブルな開閉制御
   * - aria-expanded と data-open を同期
   * - Escape キーで閉じてボタンへフォーカスを戻す
   * - メニュー内リンクをクリックしたら自動で閉じる
   */
  const initMobileNav = () => {
    const toggle = document.querySelector('.nav-toggle');
    if (!toggle) return;

    const navId = toggle.getAttribute('aria-controls');
    const nav = navId ? document.getElementById(navId) : null;
    if (!nav) return;

    const setOpen = (isOpen) => {
      toggle.setAttribute('aria-expanded', String(isOpen));
      toggle.setAttribute('aria-label', isOpen ? 'メニューを閉じる' : 'メニューを開く');
      nav.dataset.open = String(isOpen);
    };

    toggle.addEventListener('click', () => {
      const isCurrentlyOpen = toggle.getAttribute('aria-expanded') === 'true';
      setOpen(!isCurrentlyOpen);
    });

    nav.addEventListener('click', (event) => {
      if (event.target instanceof Element && event.target.closest('a')) {
        setOpen(false);
      }
    });

    document.addEventListener('keydown', (event) => {
      if (event.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') {
        setOpen(false);
        toggle.focus();
      }
    });
  };

  initCurrentYear();
  initMobileNav();
})();
