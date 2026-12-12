"""Version history (更新履歴) pages for all 17 site languages.

Data: scripts/changelog.json. Each published App Store version gets one entry
(newest first) with the same lines as that version's App Store "What's New".
Entries whose date is null are prepared but not shown yet.
"""
from __future__ import annotations

import json
from html import escape
from pathlib import Path

CHANGELOG_PATH = Path(__file__).resolve().parent / "changelog.json"

CHANGELOG_TEXT: dict[str, tuple[str, str]] = {
    "en": ("Version History", "What changed in each update of the SCP Docs app."),
    "ja": ("更新履歴", "SCP docs アプリの各バージョンで変わったことです。"),
    "fr": ("Historique des versions", "Les changements de chaque mise à jour de l’app SCP Docs."),
    "ru": ("История версий", "Что изменилось в каждом обновлении приложения SCP Docs."),
    "ko": ("업데이트 내역", "SCP Docs 앱의 버전별 변경 사항입니다."),
    "es": ("Historial de versiones", "Los cambios de cada actualización de la app SCP Docs."),
    "pl": ("Historia wersji", "Zmiany w każdej aktualizacji aplikacji SCP Docs."),
    "cs": ("Historie verzí", "Změny v jednotlivých aktualizacích aplikace SCP Docs."),
    "de": ("Versionsverlauf", "Was sich mit jedem Update der App SCP Docs geändert hat."),
    "it": ("Cronologia versioni", "Le novità di ogni aggiornamento dell’app SCP Docs."),
    "pt-BR": ("Histórico de versões", "O que mudou em cada atualização do app SCP Docs."),
    "th": ("ประวัติเวอร์ชัน", "สิ่งที่เปลี่ยนแปลงในการอัปเดตแต่ละครั้งของแอป SCP Docs"),
    "vi": ("Lịch sử phiên bản", "Những thay đổi trong từng bản cập nhật của ứng dụng SCP Docs."),
    "zh-Hans": ("版本历史", "SCP Docs 应用每个版本的更新内容。"),
    "zh-Hant": ("版本紀錄", "SCP Docs App 每個版本的更新內容。"),
    "tr": ("Sürüm geçmişi", "SCP Docs uygulamasının her güncellemesinde değişenler."),
    "id": ("Riwayat versi", "Perubahan di setiap pembaruan aplikasi SCP Docs."),
}


def load_changelog() -> list[dict]:
    data = json.loads(CHANGELOG_PATH.read_text(encoding="utf-8"))
    return data["versions"]


def published_versions() -> list[dict]:
    return [v for v in load_changelog() if v.get("date")]


def changelog_body(lang: str, app_store_url: str) -> str:
    title, lede = CHANGELOG_TEXT[lang]
    rows = []
    for entry in published_versions():
        notes = entry["notes"].get(lang) or entry["notes"]["en"]
        items = "\n".join(f"              <li>{escape(line)}</li>" for line in notes)
        rows.append(
            f"""          <article class="card changelog-entry" id="v{escape(entry['version'])}">
            <h2 class="section-title">{escape(entry['version'])}
              <span class="ft-muted" style="font-size:0.8em;font-weight:400;margin-left:8px;">
                <time datetime="{escape(entry['date'])}">{escape(entry['date'])}</time></span></h2>
            <ul class="ft-list" style="margin-bottom:0;">
{items}
            </ul>
          </article>"""
        )
    entries = "\n".join(rows)
    return f"""
    <main class="main-pad">
      <section aria-labelledby="changelog-title">
        <h1 id="changelog-title" class="hero-title">{escape(title)}</h1>
        <p class="lede">{escape(lede)}</p>
        <div class="changelog-list" style="display:grid;gap:16px;margin-top:20px;">
{entries}
        </div>
      </section>
    </main>"""
