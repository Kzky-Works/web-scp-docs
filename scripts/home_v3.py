"""Home page v3: the site's own tools first, the iOS app after — across all 17 locales."""
from __future__ import annotations

from html import escape

HOME_V3_LANGS = {
    "en", "ja", "fr", "ru", "ko", "es", "pl",
    "cs", "de", "it", "pt-BR", "th", "vi", "zh-Hans", "zh-Hant", "tr", "id",
}

HEADER_TAGLINE: dict[str, str] = {
    "ja": "SCP報告書の検索・おすすめ・解説ガイド",
    "en": "Search, picks and guides for SCP reports",
    "fr": "Recherche, sélections et guides SCP",
    "ru": "Поиск, подборки и разборы статей SCP",
    "ko": "SCP 보고서 검색·추천·해설 가이드",
    "es": "Búsqueda, selecciones y guías SCP",
    "pl": "Wyszukiwarka, polecenia i przewodniki SCP",
    "cs": "Vyhledávání, výběry a průvodci SCP",
    "de": "Suche, Empfehlungen & Guides für SCP-Berichte",
    "it": "Ricerca, selezioni e guide ai file SCP",
    "pt-BR": "Busca, seleções e guias de relatórios SCP",
    "th": "ค้นหา แนะนำ และคู่มือรายงาน SCP",
    "vi": "Tìm kiếm, gợi ý và hướng dẫn hồ sơ SCP",
    "zh-Hans": "SCP 报告检索、推荐与解说指南",
    "zh-Hant": "SCP 報告搜尋、推薦與解說指南",
    "tr": "SCP raporları için arama, seçki ve rehber",
    "id": "Pencarian, pilihan, dan panduan laporan SCP",
}


def header_tagline(lang: str) -> str:
    return HEADER_TAGLINE.get(lang, HEADER_TAGLINE["en"])


HOME_V3_COPY: dict[str, dict[str, object]] = {
    "en": {
        "kicker": "SEARCH · 24,000+ SCP REPORTS",
        "title": "Search SCP reports worldwide<br />by number, tag, or mood",
        "lede": "Browse 24,000+ SCP reports across official sites worldwide. Read what you find on the official source page or in the SCP docs iOS app.",
        "search_lbl": "Search SCP articles", "search_ph": "Number, title, or tag (e.g. 173, antimemetic)", "search_btn": "Search",
        "chips": [("?mode=popular", "#Top rated"), ("?mode=short", "#Short reads"), ("?kind=Tale", "#Tales"), ("?kind=Canon", "#Canons"), ("?kind=GoI", "#GoI")],
        "app_hint": "Also available on iOS.", "app_hint_link": "See the app ↓",
        "tools_k": "WHAT YOU CAN DO HERE", "tools_h": "4 ways to find your next SCP",
        "t1": ("Search & filter", "Filter by tag, Object Class, length, and Wiki score", "Search catalog →"),
        "t2": ("3-Question Picker", "Answer 3 quick questions for 3 tailored SCP picks", "Start picker →"),
        "t3": ("Themed collections", "Curated lists for horror, short reads, and sci-fi", "Browse themes →"),
        "t4": ("Links & Explainers", "2,300+ verified explainer pages and video links", "Explore links →"),
        "about_k": "NEW TO SCP?", "about_h": "What is the SCP Foundation?",
        "about_p1": "The SCP Foundation is a collaborative fiction archive centered on an organization that secures, contains, and protects anomalous objects and phenomena. Writers worldwide publish stories formatted as official containment reports.",
        "about_p2": "If you're just getting started, try the 3-Question Picker or jump into #Top rated.",
        "about_note": "Works are published under CC BY-SA 3.0. Full text, authorship, and licenses remain authoritative on each official source page.",
        "app_k": "SCP DOCS APP · iPhone / iPad · Free", "app_h": "Try the SCP docs iOS app",
        "app_p": "Read SCP reports from official sites worldwide in one clean, consistent native layout on iPhone and iPad.",
        "app_li": ["Consistent, comfortable reader with 5 skins including Sigma-9 and Dossier", "Continue reading, favorites, read-later, and customizable Home", "In-app translation across official sites worldwide", "No account required, automatic iCloud sync"],
        "app_store_btn": "Download on App Store (Free)", "app_more_btn": "Explore all features →",
        "log_k": "CHANGELOG", "log_h": "Recent updates", "log_all": "All version history →",
        "x_k": "X", "x_h": "Daily SCP Spotlight", "x_p": "Daily visual SCP picks curated from official sites worldwide.", "x_cta": "Follow @SCPdocs ↗",
    },
    "fr": {
        "kicker": "RECHERCHE · 24 000+ RAPPORTS SCP",
        "title": "Explorez les rapports SCP<br />par numéro, tag ou ambiance",
        "lede": "Parcourez plus de 24 000 rapports SCP issus des sites officiels du monde entier. Lisez sur la page source officielle ou dans l'app iOS SCP docs.",
        "search_lbl": "Rechercher des articles SCP", "search_ph": "Numéro, titre ou tag (ex. 173, mémétique)", "search_btn": "Rechercher",
        "chips": [("?mode=popular", "#Mieux notés"), ("?mode=short", "#Courts"), ("?kind=Tale", "#Contes"), ("?kind=Canon", "#Canons"), ("?kind=GoI", "#GoI")],
        "app_hint": "Également sur iOS.", "app_hint_link": "Voir l'app ↓",
        "tools_k": "SUR CE SITE", "tools_h": "4 façons de trouver votre prochain SCP",
        "t1": ("Recherche avancée", "Filtrer par tag, classe d'objet, longueur et note", "Chercher →"),
        "t2": ("Quiz en 3 questions", "3 réponses rapides pour 3 recommandations SCP", "Lancer le quiz →"),
        "t3": ("Sélections par thème", "Horreur, lectures courtes, SF et classiques", "Voir les thèmes →"),
        "t4": ("Liens & Explications", "2 300+ liens vérifiés vers des analyses et vidéos", "Explorer →"),
        "about_k": "NOUVEAU ?", "about_h": "Qu'est-ce que la Fondation SCP ?",
        "about_p1": "La Fondation SCP est une œuvre de fiction collaborative dédiée à une organisation chargée de sécuriser, contenir et protéger des anomalies. Des auteurs du monde entier publient sous forme de rapports de confinement.",
        "about_p2": "Pour commencer, essayez le Quiz en 3 questions ou les articles #Mieux notés.",
        "about_note": "Les œuvres sont publiées sous licence CC BY-SA 3.0. Textes, auteurs et licences font foi sur chaque site officiel source.",
        "app_k": "APP SCP DOCS · iPhone / iPad · Gratuit", "app_h": "Essayez l'app iOS SCP docs",
        "app_p": "Lisez les rapports SCP des sites officiels du monde entier dans une mise en page claire sur iPhone et iPad.",
        "app_li": ["Lecteur épuré avec 5 thèmes dont Sigma-9 et Dossier", "Reprise de lecture, favoris, à lire plus tard et accueil personnalisable", "Traduction intégrée pour lire les sites officiels étrangers", "Sans compte requis, synchronisation iCloud automatique"],
        "app_store_btn": "Télécharger sur l'App Store (Gratuit)", "app_more_btn": "Découvrir toutes les fonctions →",
        "log_k": "HISTORIQUE", "log_h": "Mises à jour récentes", "log_all": "Tout l'historique →",
        "x_k": "X", "x_h": "SCP Spotlight quotidien", "x_p": "Chaque jour, un SCP sélectionné parmi les sites officiels du monde entier.", "x_cta": "Suivre @SCPdocs ↗",
    },
    "ru": {
        "kicker": "ПОИСК · 24 000+ СТАТЕЙ SCP",
        "title": "Ищите статьи SCP со всего мира<br />по номеру, тегам и настроению",
        "lede": "Более 24 000 отчётов SCP с официальных сайтов по всему миру. Читайте на официальном сайте или в приложении SCP docs для iOS.",
        "search_lbl": "Поиск статей SCP", "search_ph": "Номер, название или тег (напр. 173)", "search_btn": "Найти",
        "chips": [("?mode=popular", "#Топ"), ("?mode=short", "#Короткие"), ("?kind=Tale", "#Рассказы"), ("?kind=Canon", "#Каноны"), ("?kind=GoI", "#СО")],
        "app_hint": "Есть приложение для iOS.", "app_hint_link": "О приложении ↓",
        "tools_k": "ВОЗМОЖНОСТИ САЙТА", "tools_h": "4 способа найти следующий SCP",
        "t1": ("Поиск по фильтрам", "Теги, класс объекта, объём и рейтинг", "Открыть поиск →"),
        "t2": ("Подбор за 3 вопроса", "Ответьте на 3 вопроса и получите 3 статьи", "Подобрать →"),
        "t3": ("Подборки по темам", "Хоррор, короткие тексты, фантастика", "Смотреть темы →"),
        "t4": ("Ссылки и разборы", "2 300+ проверенных разборов и видео", "К ссылкам →"),
        "about_k": "НОВИЧКАМ", "about_h": "Что такое SCP Foundation?",
        "about_p1": "SCP Foundation — это коллективный литературный проект о вымышленной организации, обеспечивающей содержание аномальных объектов и явлений. Авторы по всему миру пишут тексты в формате научных и секретных отчётов.",
        "about_p2": "Если вы только начинаете, попробуйте «Подбор за 3 вопроса» или раздел #Топ.",
        "about_note": "Материалы публикуются по лицензии CC BY-SA 3.0. Первоисточником текста, авторства и лицензии остаются официальные сайты.",
        "app_k": "ПРИЛОЖЕНИЕ SCP DOCS · iPhone / iPad · Бесплатно", "app_h": "Попробуйте приложение SCP docs для iOS",
        "app_p": "Читайте отчёты SCP с официальных сайтов мира в едином удобном оформлении на iPhone и iPad.",
        "app_li": ["Комфортный ридер с 5 темами, включая Sigma-9 и Dossier", "Продолжение чтения, избранное, «прочитать позже» и настройка главной", "Встроенный перевод статей с зарубежных официальных сайтов", "Без регистрации, автоматическая синхронизация через iCloud"],
        "app_store_btn": "Скачать в App Store (бесплатно)", "app_more_btn": "Все возможности приложения →",
        "log_k": "ОБНОВЛЕНИЯ", "log_h": "Последние обновления", "log_all": "Вся история версий →",
        "x_k": "X", "x_h": "Ежедневный SCP Spotlight", "x_p": "Каждый день делимся интересными объектами с официальных сайтов SCP.", "x_cta": "Подписаться на @SCPdocs ↗",
    },
    "ko": {
        "kicker": "검색 · 24,000+ SCP 보고서",
        "title": "전 세계 SCP 보고서를<br />번호·태그·분위기로 찾기",
        "lede": "전 세계 공식 사이트의 24,000편 이상 SCP 보고서를 한눈에 탐색하세요. 찾은 문서는 공식 위키 또는 SCP docs iOS 앱에서 바로 읽을 수 있습니다.",
        "search_lbl": "SCP 문서 검색", "search_ph": "번호, 제목 또는 태그 (예: 173, 인식재해)", "search_btn": "검색",
        "chips": [("?mode=popular", "#고평점"), ("?mode=short", "#짧은글"), ("?kind=Tale", "#이야기"), ("?kind=Canon", "#카논"), ("?kind=GoI", "#요주의단체")],
        "app_hint": "iOS 앱도 준비되어 있습니다.", "app_hint_link": "앱 보기 ↓",
        "tools_k": "이 사이트에서 할 수 있는 일", "tools_h": "SCP를 찾는 4가지 방법",
        "t1": ("조건으로 검색", "태그, 등급, 길이, 평점으로 정밀 필터링", "문서 검색 →"),
        "t2": ("3문 추천 진단", "3가지 질문에 답하면 딱 맞는 3편 추천", "진단하기 →"),
        "t3": ("테마별 읽기", "공포, 단편, SF 등 기분에 맞는 추천 목록", "테마 보기 →"),
        "t4": ("해설·링크 모음", "나무위키 및 검증된 해설 2,300편 이상 연결", "해설 찾기 →"),
        "about_k": "처음이신가요?", "about_h": "SCP 재단이란?",
        "about_p1": "SCP 재단은 변칙적인 개체와 현상을 ‘확보·격리·보호’하는 가상의 조직을 무대로 한 공동 창작 아카이브입니다. 전 세계 창작자들이 격리 보고서 형식으로 작품을 발표합니다.",
        "about_p2": "처음이라면 ‘3문 추천 진단’이나 ‘#고평점’부터 읽어 보세요.",
        "about_note": "작품은 CC BY-SA 3.0으로 공개됩니다. 본문·저작자·라이선스는 각 공식 사이트가 정본입니다.",
        "app_k": "SCP DOCS 앱 · iPhone / iPad · 무료", "app_h": "SCP docs iOS 앱도 사용해 보세요",
        "app_p": "iPhone·iPad에서 전 세계 공식 사이트의 SCP 보고서를 깔끔하고 일관된 레이아웃으로 읽을 수 있습니다.",
        "app_li": ["Sigma-9·Dossier 포함 5가지 스킨과 읽기 편한 리더", "이어 읽기, 즐겨찾기, 나중에 읽기, 홈 화면 커스터마이즈", "해외 공식 사이트 문서도 앱 내 번역으로 바로 읽기", "계정 가입 불필요, iCloud 자동 동기화"],
        "app_store_btn": "App Store에서 무료 다운로드", "app_more_btn": "앱 기능 자세히 보기 →",
        "log_k": "업데이트 기록", "log_h": "최근 업데이트", "log_all": "전체 업데이트 기록 →",
        "x_k": "X", "x_h": "매일 SCP Spotlight", "x_p": "전 세계 공식 사이트에서 고른 SCP를 매일 소개합니다.", "x_cta": "@SCPdocs 팔로우 ↗",
    },
    "es": {
        "kicker": "BÚSQUEDA · 24.000+ INFORMES SCP",
        "title": "Busca informes SCP del mundo<br />por número, etiqueta o estilo",
        "lede": "Explora más de 24.000 informes SCP de los sitios oficiales en todo el mundo. Léelos en la página oficial o en la app de iOS SCP docs.",
        "search_lbl": "Buscar artículos SCP", "search_ph": "Número, título o etiqueta (ej. 173, memético)", "search_btn": "Buscar",
        "chips": [("?mode=popular", "#Top"), ("?mode=short", "#Breves"), ("?kind=Tale", "#Relatos"), ("?kind=Canon", "#Cánones"), ("?kind=GoI", "#GdI")],
        "app_hint": "También disponible en iOS.", "app_hint_link": "Ver la app ↓",
        "tools_k": "QUÉ PUEDES HACER AQUÍ", "tools_h": "4 formas de encontrar tu próximo SCP",
        "t1": ("Buscar con filtros", "Filtra por etiqueta, clase, longitud y puntuación", "Buscar →"),
        "t2": ("Selector en 3 preguntas", "3 respuestas rápidas para 3 SCP a tu medida", "Probar test →"),
        "t3": ("Colecciones temáticas", "Listas de terror, lecturas breves y ciencia ficción", "Ver temas →"),
        "t4": ("Enlaces y explicaciones", "2.300+ enlaces verificados a análisis y videos", "Ver enlaces →"),
        "about_k": "¿NUEVO EN SCP?", "about_h": "¿Qué es la Fundación SCP?",
        "about_p1": "La Fundación SCP es un proyecto de ficción colaborativa centrado en una organización que asegura, contiene y protege anomalías. Autores de todo el mundo publican historias en formato de informes de contención.",
        "about_p2": "Si acabas de llegar, prueba el Selector en 3 preguntas o entra en #Top.",
        "about_note": "Las obras se publican bajo CC BY-SA 3.0. Texto, autoría y licencias pertenecen a cada sitio oficial fuente.",
        "app_k": "APP SCP DOCS · iPhone / iPad · Gratis", "app_h": "Prueba la app SCP docs para iOS",
        "app_p": "Lee informes SCP de los sitios oficiales de todo el mundo con un diseño claro en iPhone y iPad.",
        "app_li": ["Lector cómodo con 5 temas, incluidos Sigma-9 y Dossier", "Seguir leyendo, favoritos, leer después e Inicio personalizable", "Traducción integrada para leer sitios oficiales en otros idiomas", "Sin cuenta necesaria, sincronización automática con iCloud"],
        "app_store_btn": "Descargar en App Store (Gratis)", "app_more_btn": "Ver todas las funciones →",
        "log_k": "HISTORIAL", "log_h": "Actualizaciones recientes", "log_all": "Ver todo el historial →",
        "x_k": "X", "x_h": "SCP Spotlight diario", "x_p": "Cada día destacamos un SCP seleccionado de los sitios oficiales del mundo.", "x_cta": "Seguir a @SCPdocs ↗",
    },
    "pl": {
        "kicker": "SZUKAJ · 24 000+ RAPORTÓW SCP",
        "title": "Szukaj raportów SCP ze świata<br />po numerze, tagu lub klimacie",
        "lede": "Przeglądaj ponad 24 000 raportów SCP z oficjalnych stron na świecie. Czytaj na stronie źródłowej lub w aplikacji SCP docs na iOS.",
        "search_lbl": "Szukaj artykułów SCP", "search_ph": "Numer, tytuł lub tag (np. 173, umysłowe)", "search_btn": "Szukaj",
        "chips": [("?mode=popular", "#Top"), ("?mode=short", "#Krótkie"), ("?kind=Tale", "#Opowieści"), ("?kind=Canon", "#Kanony"), ("?kind=GoI", "#GoI")],
        "app_hint": "Dostępna również na iOS.", "app_hint_link": "Zobacz aplikację ↓",
        "tools_k": "CO ZROBISZ NA TEJ STRONIE", "tools_h": "4 sposoby na znalezienie kolejnego SCP",
        "t1": ("Szukaj z filtrami", "Tagi, klasa obiektu, długość i ocena Wiki", "Szukaj →"),
        "t2": ("Quiz w 3 pytaniach", "3 odpowiedzi i 3 dopasowane propozycje SCP", "Rozpocznij →"),
        "t3": ("Kolekcje tematyczne", "Horror, krótkie teksty, sci-fi i klasyki", "Zobacz tematy →"),
        "t4": ("Linki i omówienia", "Ponad 2 300 zweryfikowanych linków do omówień", "Przeglądaj →"),
        "about_k": "NOWY W SCP?", "about_h": "Czym jest Fundacja SCP?",
        "about_p1": "Fundacja SCP to wspólny projekt literacki o organizacji zajmującej się zabezpieczaniem, przechowywaniem i ochroną anomalii. Autorzy z całego świata publikują teksty w formie raportów badawczych.",
        "about_p2": "Na początek wypróbuj Quiz w 3 pytaniach albo kolekcję #Top.",
        "about_note": "Utwory są udostępniane na licencji CC BY-SA 3.0. Treść, autorstwo i licencje pozostają na oficjalnych stronach źródłowych.",
        "app_k": "APLIKACJA SCP DOCS · iPhone / iPad · Bezpłatna", "app_h": "Wypróbuj SCP docs na iOS",
        "app_p": "Czytaj raporty SCP z oficjalnych stron na świecie w jednym czytelnym układzie na iPhonie i iPadzie.",
        "app_li": ["Czytelny reader z 5 motywami, w tym Sigma-9 i Dossier", "Kontynuuj czytanie, ulubione, do przeczytania i własny ekran główny", "Wbudowane tłumaczenie artykułów z zagranicznych stron oficjalnych", "Bez konta, automatyczna synchronizacja przez iCloud"],
        "app_store_btn": "Pobierz z App Store (Bezpłatnie)", "app_more_btn": "Zobacz wszystkie funkcje →",
        "log_k": "HISTORIA ZMIAN", "log_h": "Ostatnie aktualizacje", "log_all": "Pełna historia wersji →",
        "x_k": "X", "x_h": "Codzienny SCP Spotlight", "x_p": "Codziennie prezentujemy wybrane SCP z oficjalnych stron na świecie.", "x_cta": "Obserwuj @SCPdocs ↗",
    },
    "cs": {
        "kicker": "HLEDÁNÍ · 24 000+ ZPRÁV SCP",
        "title": "Hledejte zprávy SCP z celého světa<br />podle čísla, štítku nebo nálady",
        "lede": "Procházejte přes 24 000 zpráv SCP z oficiálních stránek po celém světě. Čtěte na oficiálním webu nebo v aplikaci SCP docs pro iOS.",
        "search_lbl": "Hledat články SCP", "search_ph": "Číslo, název nebo štítek (např. 173)", "search_btn": "Hledat",
        "chips": [("?mode=popular", "#Top"), ("?mode=short", "#Krátké"), ("?kind=Tale", "#Příběhy"), ("?kind=Canon", "#Kánony"), ("?kind=GoI", "#GoI")],
        "app_hint": "K dispozici také na iOS.", "app_hint_link": "Zobrazit aplikaci ↓",
        "tools_k": "CO ZDE MŮŽETE DĚLAT", "tools_h": "4 způsoby, jak najít další SCP",
        "t1": ("Hledání s filtry", "Štítky, třída objektu, délka a hodnocení", "Hledat →"),
        "t2": ("Výběr ve 3 otázkách", "3 krátké otázky a 3 doporučení na míru", "Spustit výběr →"),
        "t3": ("Tematické výběry", "Horor, krátké čtení, sci-fi a klasiky", "Procházet →"),
        "t4": ("Odkazy a rozbory", "Přes 2 300 ověřených odkazů na rozbory a videa", "Otevřít odkazy →"),
        "about_k": "JSTE TU POPRVÉ?", "about_h": "Co je SCP Nadace?",
        "about_p1": "SCP Nadace je komunitní literární archiv o fiktivní organizaci, která zajišťuje, zadržuje a chrání anomální objekty a jevy. Autoři po celém světě publikují příběhy ve formě oficiálních zpráv.",
        "about_p2": "Pro začátek vyzkoušejte Výběr ve 3 otázkách nebo štítek #Top.",
        "about_note": "Díla jsou publikována pod licencí CC BY-SA 3.0. Texty, autorství a licence jsou závazné na jednotlivých oficiálních stránkách.",
        "app_k": "APLIKACE SCP DOCS · iPhone / iPad · Zdarma", "app_h": "Vyzkoušejte aplikaci SCP docs pro iOS",
        "app_p": "Čtěte zprávy SCP z oficiálních webů po celém světě v jednotném přehledném vzhledu na iPhonu a iPadu.",
        "app_li": ["Přehledná čtečka s 5 tématy včetně Sigma-9 a Dossier", "Pokračovat ve čtení, oblíbené, na později a vlastní domovská obrazovka", "Překlad přímo v aplikaci pro zahraniční oficiální stránky", "Bez registrace, automatická synchronizace přes iCloud"],
        "app_store_btn": "Stáhnout v App Store (Zdarma)", "app_more_btn": "Zobrazit všechny funkce →",
        "log_k": "HISTORIE VERZÍ", "log_h": "Nedávné aktualizace", "log_all": "Celá historie verzí →",
        "x_k": "X", "x_h": "Denní SCP Spotlight", "x_p": "Každý den představujeme vybrané SCP z oficiálních webů po světě.", "x_cta": "Sledovat @SCPdocs ↗",
    },
    "de": {
        "kicker": "SUCHE · 24.000+ SCP-BERICHTE",
        "title": "Finde SCP-Berichte weltweit<br />nach Nummer, Tag oder Stimmung",
        "lede": "Durchsuche über 24.000 SCP-Berichte offizieller Seiten weltweit. Lies direkt auf der offiziellen Quellseite oder in der SCP docs iOS-App.",
        "search_lbl": "SCP-Artikel suchen", "search_ph": "Nummer, Titel oder Tag (z. B. 173, memetisch)", "search_btn": "Suchen",
        "chips": [("?mode=popular", "#Top"), ("?mode=short", "#Kurz"), ("?kind=Tale", "#Geschichten"), ("?kind=Canon", "#Kanons"), ("?kind=GoI", "#GoI")],
        "app_hint": "Auch als iOS-App verfügbar.", "app_hint_link": "App ansehen ↓",
        "tools_k": "AUF DIESER SEITE", "tools_h": "4 Wege zu deinem nächsten SCP",
        "t1": ("Suche & Filter", "Nach Tag, Objektklasse, Länge und Bewertung filtern", "Katalog öffnen →"),
        "t2": ("3-Fragen-Finder", "3 kurze Fragen für 3 passende Empfehlungen", "Finder starten →"),
        "t3": ("Themen-Sammlungen", "Horror, Kurzgeschichten, Sci-Fi und Klassiker", "Themen ansehen →"),
        "t4": ("Links & Erklärungen", "Über 2.300 geprüfte Erklär- und Video-Links", "Links öffnen →"),
        "about_k": "NEU BEI SCP?", "about_h": "Was ist die SCP Foundation?",
        "about_p1": "Die SCP Foundation ist ein gemeinschaftliches Fiktionsarchiv rund um eine Organisation, die anomale Objekte und Phänomene sichert, eindämmt und schützt. Autorinnen und Autoren weltweit schreiben in Form von Aktenberichten.",
        "about_p2": "Für den Einstieg eignen sich der 3-Fragen-Finder oder #Top.",
        "about_note": "Werke erscheinen unter CC BY-SA 3.0. Volltext, Urheberschaft und Lizenzen bleiben auf den jeweiligen offiziellen Quellseiten maßgeblich.",
        "app_k": "SCP DOCS APP · iPhone / iPad · Kostenlos", "app_h": "Probier die SCP docs iOS-App aus",
        "app_p": "Lies SCP-Berichte offizieller Seiten weltweit in einem klaren, einheitlichen Layout auf iPhone und iPad.",
        "app_li": ["Angenehmer Reader mit 5 Skins inkl. Sigma-9 und Dossier", "Weiterlesen, Favoriten, Später lesen und anpassbarer Startbildschirm", "Integrierte Übersetzung für fremdsprachige offizielle Seiten", "Kein Konto nötig, automatischer iCloud-Sync"],
        "app_store_btn": "Im App Store laden (Kostenlos)", "app_more_btn": "Alle Funktionen ansehen →",
        "log_k": "CHANGELOG", "log_h": "Neueste Updates", "log_all": "Gesamte Versionshistorie →",
        "x_k": "X", "x_h": "Tägliches SCP Spotlight", "x_p": "Tägliche SCP-Empfehlungen aus offiziellen Archiven weltweit.", "x_cta": "@SCPdocs folgen ↗",
    },
    "it": {
        "kicker": "RICERCA · 24.000+ RAPPORTI SCP",
        "title": "Cerca rapporti SCP dal mondo<br />per numero, tag o atmosfera",
        "lede": "Esplora oltre 24.000 rapporti SCP dai siti ufficiali nel mondo. Leggi sulla pagina sorgente ufficiale o nell'app iOS SCP docs.",
        "search_lbl": "Cerca articoli SCP", "search_ph": "Numero, titolo o tag (es. 173, memetico)", "search_btn": "Cerca",
        "chips": [("?mode=popular", "#Più votati"), ("?mode=short", "#Brevi"), ("?kind=Tale", "#Racconti"), ("?kind=Canon", "#Canoni"), ("?kind=GoI", "#GdI")],
        "app_hint": "Disponibile anche su iOS.", "app_hint_link": "Scopri l'app ↓",
        "tools_k": "COSA PUOI FARE QUI", "tools_h": "4 modi per trovare il prossimo SCP",
        "t1": ("Cerca e filtra", "Filtra per tag, classe oggetto, lunghezza e voto", "Apri catalogo →"),
        "t2": ("Quiz in 3 domande", "3 risposte veloci per 3 consigli su misura", "Inizia il quiz →"),
        "t3": ("Raccolte tematiche", "Horror, letture brevi, fantascienza e classici", "Sfoglia temi →"),
        "t4": ("Link e spiegazioni", "Oltre 2.300 link verificati a guide e video", "Esplora link →"),
        "about_k": "NUOVO QUI?", "about_h": "Cos'è la Fondazione SCP?",
        "about_p1": "La Fondazione SCP è un archivio di narrativa collaborativa incentrato su un'organizzazione che assicura, contiene e protegge oggetti e fenomeni anomali, raccontati in forma di rapporti ufficiali.",
        "about_p2": "Per iniziare, prova il Quiz in 3 domande oppure #Più votati.",
        "about_note": "Le opere sono pubblicate con licenza CC BY-SA 3.0. Testo, autori e licenze restano autorevoli sulle pagine ufficiali di origine.",
        "app_k": "APP SCP DOCS · iPhone / iPad · Gratis", "app_h": "Prova l'app iOS SCP docs",
        "app_p": "Leggi i rapporti SCP dai siti ufficiali di tutto il mondo in un layout pulito e coerente su iPhone e iPad.",
        "app_li": ["Lettore confortevole con 5 skin, incluse Sigma-9 e Dossier", "Continua a leggere, preferiti, da leggere e Home personalizzabile", "Traduzione in-app per i siti ufficiali esteri", "Nessun account richiesto, sincronizzazione iCloud automatica"],
        "app_store_btn": "Scarica su App Store (Gratis)", "app_more_btn": "Scopri tutte le funzioni →",
        "log_k": "AGGIORNAMENTI", "log_h": "Ultime novità", "log_all": "Tutta la cronologia →",
        "x_k": "X", "x_h": "SCP Spotlight giornaliero", "x_p": "Ogni giorno un SCP selezionato dai siti ufficiali di tutto il mondo.", "x_cta": "Segui @SCPdocs ↗",
    },
    "pt-BR": {
        "kicker": "BUSCA · 24.000+ RELATÓRIOS SCP",
        "title": "Encontre relatórios SCP do mundo<br />por número, tag ou clima",
        "lede": "Explore mais de 24.000 relatórios SCP de sites oficiais no mundo todo. Leia na página oficial de origem ou no app iOS SCP docs.",
        "search_lbl": "Buscar artigos SCP", "search_ph": "Número, título ou tag (ex. 173, memético)", "search_btn": "Buscar",
        "chips": [("?mode=popular", "#Mais votados"), ("?mode=short", "#Curtos"), ("?kind=Tale", "#Contos"), ("?kind=Canon", "#Cânones"), ("?kind=GoI", "#GdI")],
        "app_hint": "Também disponível para iOS.", "app_hint_link": "Ver o app ↓",
        "tools_k": "O QUE FAZER AQUI", "tools_h": "4 jeitos de achar seu próximo SCP",
        "t1": ("Buscar com filtros", "Filtre por tag, classe, tamanho e nota Wiki", "Abrir catálogo →"),
        "t2": ("Quiz em 3 perguntas", "3 respostas rápidas para 3 recomendações sob medida", "Começar quiz →"),
        "t3": ("Coleções temáticas", "Terror, leituras curtas, sci-fi e clássicos", "Ver temas →"),
        "t4": ("Links e explicações", "Mais de 2.300 links verificados de guias e vídeos", "Explorar links →"),
        "about_k": "NOVO POR AQUI?", "about_h": "O que é a Fundação SCP?",
        "about_p1": "A Fundação SCP é um projeto colaborativo de ficção sobre uma organização que assegura, contém e protege objetos e fenômenos anômalos, escrito no formato de relatórios de contenção.",
        "about_p2": "Para começar, experimente o Quiz em 3 perguntas ou os #Mais votados.",
        "about_note": "As obras são publicadas sob CC BY-SA 3.0. Texto, autoria e licenças permanecem nos sites oficiais de origem.",
        "app_k": "APP SCP DOCS · iPhone / iPad · Grátis", "app_h": "Experimente o app SCP docs no iOS",
        "app_p": "Leia relatórios SCP de sites oficiais do mundo inteiro em um layout limpo e consistente no iPhone e iPad.",
        "app_li": ["Leitor confortável com 5 skins, incluindo Sigma-9 e Dossier", "Continuar lendo, favoritos, ler depois e tela inicial personalizável", "Tradução integrada para artigos de outros idiomas oficiais", "Sem criar conta, sincronização automática via iCloud"],
        "app_store_btn": "Baixar na App Store (Grátis)", "app_more_btn": "Ver todos os recursos →",
        "log_k": "ATUALIZAÇÕES", "log_h": "Atualizações recentes", "log_all": "Todo o histórico →",
        "x_k": "X", "x_h": "SCP Spotlight diário", "x_p": "Todo dia um SCP escolhido dos sites oficiais pelo mundo.", "x_cta": "Seguir @SCPdocs ↗",
    },
    "th": {
        "kicker": "ค้นหา · รายงาน SCP กว่า 24,000 เรื่อง",
        "title": "ค้นหารายงาน SCP จากทั่วโลก<br />ตามรหัส แท็ก หรืออารมณ์",
        "lede": "ค้นหารายงาน SCP กว่า 24,000 เรื่องจากเว็บไซต์ทางการทั่วโลก อ่านได้ทันทีบนหน้าต้นฉบับทางการ หรือในแอป iOS SCP docs",
        "search_lbl": "ค้นหาบทความ SCP", "search_ph": "รหัส ชื่อ หรือแท็ก (เช่น 173, humanoid)", "search_btn": "ค้นหา",
        "chips": [("?mode=popular", "#ยอดนิยม"), ("?mode=short", "#อ่านสั้น"), ("?kind=Tale", "#เรื่องสั้น"), ("?kind=Canon", "#แคนนอน"), ("?kind=GoI", "#GoI")],
        "app_hint": "มีแอปสำหรับ iOS ด้วย", "app_hint_link": "ดูรายละเอียดแอป ↓",
        "tools_k": "สิ่งที่ทำได้บนเว็บนี้", "tools_h": "4 วิธีค้นหาบทความ SCP ถัดไป",
        "t1": ("ค้นหาและกรอง", "กรองด้วยแท็ก ระดับวัตถุ ความยาว และคะแนน", "เปิดแค็ตตาล็อก →"),
        "t2": ("แนะนำด้วย 3 คำถาม", "ตอบ 3 ข้อเพื่อรับบทความแนะนำ 3 เรื่อง", "เริ่มเลย →"),
        "t3": ("อ่านตามธีม", "รวมลิสต์แนวสยองขวัญ อ่านสั้น และไซไฟ", "ดูธีมทั้งหมด →"),
        "t4": ("ลิงก์และคู่มืออธิบาย", "รวมลิงก์อธิบายที่ตรวจสอบแล้วกว่า 2,300 เรื่อง", "ดูลิงก์ →"),
        "about_k": "เพิ่งเริ่มต้น?", "about_h": "สถาบัน SCP คืออะไร?",
        "about_p1": "สถาบัน SCP คือคลังงานเขียนร่วมกันเกี่ยวกับองค์กรสมมติที่ทำหน้าที่กักกันและปกป้องวัตถุและปรากฏการณ์ผิดปกติ โดยเขียนในรูปแบบรายงานทางการ",
        "about_p2": "หากเพิ่งเริ่มต้น ลองใช้เครื่องมือแนะนำด้วย 3 คำถาม หรือเริ่มจาก #ยอดนิยม",
        "about_note": "ผลงานเผยแพร่ภายใต้สัญญาอนุญาต CC BY-SA 3.0 เนื้อหา ผู้เขียน และลิขสิทธิ์ยึดตามเว็บไซต์ทางการต้นฉบับ",
        "app_k": "แอป SCP DOCS · iPhone / iPad · ฟรี", "app_h": "ลองใช้แอป SCP docs บน iOS",
        "app_p": "อ่านรายงาน SCP จากเว็บไซต์ทางการทั่วโลกในรูปแบบที่อ่านง่ายเหมือนกันบน iPhone และ iPad",
        "app_li": ["หน้าอ่านสบายตาพร้อม 5 สกิน รวม Sigma-9 และ Dossier", "อ่านต่อจากเดิม รายการโปรด อ่านภายหลัง และปรับแต่งหน้าหลักได้", "แปลภาษาในแอปสำหรับบทความจากเว็บไซต์ทางการต่างประเทศ", "ไม่ต้องสมัครบัญชี ซิงก์ผ่าน iCloud อัตโนมัติ"],
        "app_store_btn": "ดาวน์โหลดบน App Store (ฟรี)", "app_more_btn": "ดูคุณสมบัติทั้งหมด →",
        "log_k": "ประวัติอัปเดต", "log_h": "อัปเดตล่าสุด", "log_all": "ดูประวัติทั้งหมด →",
        "x_k": "X", "x_h": "SCP Spotlight ประจำวัน", "x_p": "คัดสรรบทความ SCP น่าสนใจจากเว็บไซต์ทางการทั่วโลกทุกวัน", "x_cta": "ติดตาม @SCPdocs ↗",
    },
    "vi": {
        "kicker": "TÌM KIẾM · HƠN 24.000 HỒ SƠ SCP",
        "title": "Tìm hồ sơ SCP toàn cầu<br />theo mã số, thẻ hoặc cảm xúc",
        "lede": "Khám phá hơn 24.000 hồ sơ SCP từ các trang chính thức trên toàn thế giới. Đọc trực tiếp tại trang gốc hoặc trong ứng dụng SCP docs trên iOS.",
        "search_lbl": "Tìm bài viết SCP", "search_ph": "Mã số, tiêu đề hoặc thẻ (VD: 173, kinh-dị)", "search_btn": "Tìm kiếm",
        "chips": [("?mode=popular", "#Nổi bật"), ("?mode=short", "#Đọc nhanh"), ("?kind=Tale", "#Truyện"), ("?kind=Canon", "#Canon"), ("?kind=GoI", "#GoI")],
        "app_hint": "Có sẵn ứng dụng iOS.", "app_hint_link": "Xem ứng dụng ↓",
        "tools_k": "TÍNH NĂNG TRÊN TRANG", "tools_h": "4 cách tìm bài SCP tiếp theo",
        "t1": ("Tìm kiếm & lọc", "Lọc theo thẻ, phân loại, độ dài và điểm Wiki", "Mở danh mục →"),
        "t2": ("Gợi ý 3 câu hỏi", "Trả lời 3 câu để nhận ngay 3 bài SCP hợp gu", "Bắt đầu →"),
        "t3": ("Bộ sưu tập chủ đề", "Danh sách kinh dị, đọc nhanh, khoa học viễn tưởng", "Xem chủ đề →"),
        "t4": ("Liên kết & giải thích", "Hơn 2.300 liên kết bài và video giải thích uy tín", "Khám phá →"),
        "about_k": "MỚI BIẾT ĐẾN SCP?", "about_h": "Tổ Chức SCP là gì?",
        "about_p1": "Tổ Chức SCP là kho sáng tác cộng đồng xoay quanh một tổ chức hư cấu chuyên lưu giữ, quản thúc và bảo vệ các vật thể cùng hiện tượng dị thường, được viết dưới dạng hồ sơ báo cáo.",
        "about_p2": "Nếu mới bắt đầu, hãy thử Gợi ý 3 câu hỏi hoặc mục #Nổi bật.",
        "about_note": "Tác phẩm phát hành theo giấy phép CC BY-SA 3.0. Toàn văn, tác giả và giấy phép thuộc về các trang wiki chính thức.",
        "app_k": "ỨNG DỤNG SCP DOCS · iPhone / iPad · Miễn phí", "app_h": "Trải nghiệm ứng dụng SCP docs trên iOS",
        "app_p": "Đọc hồ sơ SCP từ các trang chính thức toàn cầu với bố cục rõ ràng, đồng nhất trên iPhone và iPad.",
        "app_li": ["Trình đọc thoải mái với 5 giao diện gồm Sigma-9 và Dossier", "Đọc tiếp, yêu thích, đọc sau và tùy chỉnh Trang chủ", "Dịch ngay trong ứng dụng các bài viết từ trang chính thức quốc tế", "Không cần tài khoản, tự động đồng bộ qua iCloud"],
        "app_store_btn": "Tải trên App Store (Miễn phí)", "app_more_btn": "Xem đầy đủ tính năng →",
        "log_k": "LỊCH SỬ CẬP NHẬT", "log_h": "Cập nhật gần đây", "log_all": "Xem toàn bộ lịch sử →",
        "x_k": "X", "x_h": "SCP Spotlight mỗi ngày", "x_p": "Mỗi ngày giới thiệu các hồ sơ SCP chọn lọc từ các trang chính thức toàn cầu.", "x_cta": "Theo dõi @SCPdocs ↗",
    },
    "zh-Hans": {
        "kicker": "检索 · 24,000+ 篇 SCP 报告",
        "title": "按编号、标签与氛围<br />检索全球 SCP 报告",
        "lede": "一站式浏览来自全球官方站点的 24,000+ 篇 SCP 报告。找到心仪条目后，可前往官方源站或在 SCP docs iOS 应用中舒适阅读。",
        "search_lbl": "搜索 SCP 条目", "search_ph": "编号、标题或标签（如：173、模因）", "search_btn": "搜索",
        "chips": [("?mode=popular", "#高分"), ("?mode=short", "#短篇"), ("?kind=Tale", "#故事"), ("?kind=Canon", "#设定"), ("?kind=GoI", "#GoI")],
        "app_hint": "同时提供 iOS 客户端。", "app_hint_link": "了解应用 ↓",
        "tools_k": "站内探索功能", "tools_h": "4 种方式找到下一篇 SCP",
        "t1": ("条件筛选搜索", "按标签、项目等级、字数与维基评分组合筛选", "进入搜索 →"),
        "t2": ("3 题推荐测试", "回答 3 个问题，即时推荐 3 篇合胃口的作品", "开始测试 →"),
        "t3": ("按主题书单阅读", "恐怖、短篇、科幻与经典入门精选书单", "浏览主题 →"),
        "t4": ("解说与导航", "直达萌娘百科等 2,300+ 篇精选解说与视频", "查找解说 →"),
        "about_k": "初次接触？", "about_h": "什么是 SCP 基金会？",
        "about_p1": "SCP 基金会是一个围绕“控制、收容、保护”异常物体与现象的虚构组织展开的共同创作档案库，由全球创作者以研究与收容报告的形式撰写。",
        "about_p2": "如果是第一次阅读，推荐先试试“3 题推荐测试”或从 #高分 开始。",
        "about_note": "作品依据 CC BY-SA 3.0 许可发布。文章正文、作者署名与许可条款以各官方源站为正本。",
        "app_k": "SCP DOCS 应用 · iPhone / iPad · 免费", "app_h": "欢迎体验 SCP docs iOS 应用",
        "app_p": "在 iPhone 与 iPad 上以统一清爽的排版阅读来自全球官方站点的 SCP 报告。",
        "app_li": ["清爽阅读器与 5 种皮肤（含 Sigma-9 与机密档案）", "继续阅读、收藏、稍后阅读与自定义主页", "支持在应用内翻译阅读全球其他官方站点文档", "无需注册账号，iCloud 自动同步阅读记录"],
        "app_store_btn": "前往 App Store 免费下载", "app_more_btn": "查看全部应用功能 →",
        "log_k": "更新日志", "log_h": "近期更新", "log_all": "查看全部版本记录 →",
        "x_k": "X", "x_h": "每日 SCP Spotlight", "x_p": "每日精选来自全球官方站点的 SCP 推荐卡片与更新资讯。", "x_cta": "关注 @SCPdocs ↗",
    },
    "zh-Hant": {
        "kicker": "檢索 · 24,000+ 篇 SCP 報告",
        "title": "依編號、標籤與氛圍<br />探索全球 SCP 報告",
        "lede": "跨站探索來自全球官方網站的 24,000+ 篇 SCP 報告。找到感興趣的作品後，可前往官方源站或在 SCP docs iOS App 中流暢閱讀。",
        "search_lbl": "搜尋 SCP 文章", "search_ph": "編號、標題或標籤（例：173、模因）", "search_btn": "搜尋",
        "chips": [("?mode=popular", "#高分"), ("?mode=short", "#短篇"), ("?kind=Tale", "#故事"), ("?kind=Canon", "#設定"), ("?kind=GoI", "#GoI")],
        "app_hint": "亦提供 iOS 專屬 App。", "app_hint_link": "查看 App ↓",
        "tools_k": "站內探索功能", "tools_h": "4 種方式找到下一篇 SCP",
        "t1": ("條件篩選搜尋", "依標籤、項目等級、字數與維基評分自由篩選", "前往搜尋 →"),
        "t2": ("3 題推薦測試", "回答 3 個問題，立即推薦 3 篇適合的作品", "開始測試 →"),
        "t3": ("按主題書單閱讀", "恐怖、短篇、科幻與經典入門精選書單", "瀏覽主題 →"),
        "t4": ("解說與導覽", "直達萌娘百科等 2,300+ 篇驗證解說與影片", "查找解說 →"),
        "about_k": "初次接觸？", "about_h": "什麼是 SCP 基金會？",
        "about_p1": "SCP 基金會是一個圍繞「控制、收容、保護」異常物體與現象的虛構組織所建立的共同創作檔案庫，由全球創作者以收容報告形式撰寫。",
        "about_p2": "若剛入門，建議先試試「3 題推薦測試」或從 #高分 開始閱讀。",
        "about_note": "作品依 CC BY-SA 3.0 授權發布。文章本文、作者署名與授權條款皆以各官方來源網站為正本。",
        "app_k": "SCP DOCS APP · iPhone / iPad · 免費", "app_h": "歡迎體驗 SCP docs iOS App",
        "app_p": "在 iPhone 與 iPad 上以一致清爽的排版閱讀來自全球官方網站的 SCP 報告。",
        "app_li": ["舒適閱讀器與 5 種外觀（含 Sigma-9 與機密檔案）", "繼續閱讀、收藏、稍後閱讀與自訂主頁", "支援於 App 內翻譯閱讀全球其他官方網站文章", "無需註冊帳號，iCloud 自動同步閱讀紀錄"],
        "app_store_btn": "前往 App Store 免費下載", "app_more_btn": "查看全部 App 功能 →",
        "log_k": "更新日誌", "log_h": "近期更新", "log_all": "檢視全部版本紀錄 →",
        "x_k": "X", "x_h": "每日 SCP Spotlight", "x_p": "每日精選來自全球官方網站的 SCP 推薦卡片與最新動態。", "x_cta": "追蹤 @SCPdocs ↗",
    },
    "tr": {
        "kicker": "ARAMA · 24.000+ SCP RAPORU",
        "title": "Dünyadan SCP raporlarını<br />numara, etiket veya havaya göre bul",
        "lede": "Dünya genelindeki resmi sitelerden 24.000'den fazla SCP raporunu keşfet. Bulduğun makaleleri resmi kaynak sayfada veya SCP docs iOS uygulamasında oku.",
        "search_lbl": "SCP makalelerini ara", "search_ph": "Numara, başlık veya etiket (örn. 173)", "search_btn": "Ara",
        "chips": [("?mode=popular", "#Yüksek puan"), ("?mode=short", "#Kısa"), ("?kind=Tale", "#Hikaye"), ("?kind=Canon", "#Kanon"), ("?kind=GoI", "#GoI")],
        "app_hint": "iOS uygulaması da mevcut.", "app_hint_link": "Uygulamayı gör ↓",
        "tools_k": "BU SİTEDE NELER VAR", "tools_h": "Sıradaki SCP'yi bulmanın 4 yolu",
        "t1": ("Filtreli arama", "Etiket, nesne sınıfı, uzunluk ve puana göre filtrele", "Kataloğu aç →"),
        "t2": ("3 Soruda seçici", "3 kısa soruyla zevkine uygun 3 SCP önerisi al", "Teste başla →"),
        "t3": ("Temalı listeler", "Korku, kısa okumalar, bilim kurgu ve klasikler", "Temalara bak →"),
        "t4": ("Bağlantılar & rehberler", "2.300+ doğrulanmış açıklama ve video bağlantısı", "Bağlantıları gör →"),
        "about_k": "YENİ MİSİN?", "about_h": "SCP Vakfı nedir?",
        "about_p1": "SCP Vakfı, anormal nesneleri ve olayları güvence altına alan, saklayan ve koruyan kurgusal bir organizasyon etrafında yazılmış ortak bir kurgu arşividir.",
        "about_p2": "Yeni başlıyorsan 3 Soruda seçiciyi veya #Yüksek puan listesini dene.",
        "about_note": "Eserler CC BY-SA 3.0 ile yayımlanır. Metinler, yazarlık ve lisanslar resmi kaynak sayfalarda esas alınır.",
        "app_k": "SCP DOCS UYGULAMASI · iPhone / iPad · Ücretsiz", "app_h": "SCP docs iOS uygulamasını dene",
        "app_p": "Dünya genelindeki resmi sitelerden SCP raporlarını iPhone ve iPad'de temiz, tutarlı bir düzenle oku.",
        "app_li": ["Sigma-9 ve Dossier dahil 5 tema ile rahat okuyucu", "Okumaya devam et, favoriler, sonra oku ve özelleştirilebilir Ana Sayfa", "Diğer dillerdeki resmi siteler için uygulama içi çeviri", "Hesap gerekmez, otomatik iCloud eşitleme"],
        "app_store_btn": "App Store'dan Ücretsiz İndir", "app_more_btn": "Tüm özellikleri gör →",
        "log_k": "SÜRÜM GEÇMİŞİ", "log_h": "Son güncellemeler", "log_all": "Tüm sürüm geçmişi →",
        "x_k": "X", "x_h": "Günlük SCP Spotlight", "x_p": "Her gün dünya genelindeki resmi sitelerden seçilen SCP önerileri.", "x_cta": "@SCPdocs'u takip et ↗",
    },
    "id": {
        "kicker": "PENCARIAN · 24.000+ LAPORAN SCP",
        "title": "Cari laporan SCP dari seluruh dunia<br />lewat nomor, tag, atau suasana",
        "lede": "Jelajahi 24.000+ laporan SCP dari situs resmi di seluruh dunia. Baca langsung di halaman sumber resmi atau di aplikasi iOS SCP docs.",
        "search_lbl": "Cari artikel SCP", "search_ph": "Nomor, judul, atau tag (mis. 173, humanoid)", "search_btn": "Cari",
        "chips": [("?mode=popular", "#Populer"), ("?mode=short", "#Singkat"), ("?kind=Tale", "#Kisah"), ("?kind=Canon", "#Kanon"), ("?kind=GoI", "#GoI")],
        "app_hint": "Tersedia juga di iOS.", "app_hint_link": "Lihat aplikasi ↓",
        "tools_k": "FITUR DI SITUS INI", "tools_h": "4 cara menemukan SCP berikutnya",
        "t1": ("Cari & filter", "Filter berdasarkan tag, kelas objek, panjang, dan skor", "Buka katalog →"),
        "t2": ("Pemilih 3 Pertanyaan", "Jawab 3 pertanyaan singkat untuk 3 rekomendasi pas", "Mulai kuis →"),
        "t3": ("Koleksi bertema", "Daftar kurasi horor, bacaan singkat, dan sci-fi", "Lihat tema →"),
        "t4": ("Tautan & penjelasan", "2.300+ tautan penjelasan dan video terverifikasi", "Lihat tautan →"),
        "about_k": "BARU MENGENAL SCP?", "about_h": "Apa itu Yayasan SCP?",
        "about_p1": "Yayasan SCP adalah arsip fiksi kolaboratif tentang organisasi fiktif yang mengamankan, menahan, dan melindungi objek serta fenomena anomali, ditulis dalam format laporan resmi.",
        "about_p2": "Jika baru mulai, coba Pemilih 3 Pertanyaan atau jelajahi #Populer.",
        "about_note": "Karya diterbitkan di bawah CC BY-SA 3.0. Teks lengkap, penulis, dan lisensi mengacu pada setiap halaman sumber resmi.",
        "app_k": "APLIKASI SCP DOCS · iPhone / iPad · Gratis", "app_h": "Coba aplikasi SCP docs untuk iOS",
        "app_p": "Baca laporan SCP dari situs resmi di seluruh dunia dalam satu tata letak rapi di iPhone dan iPad.",
        "app_li": ["Pembaca nyaman dengan 5 tema termasuk Sigma-9 dan Dossier", "Lanjutkan membaca, favorit, baca nanti, dan Beranda yang bisa diatur", "Terjemahan dalam aplikasi untuk situs resmi bahasa lain", "Tanpa akun, sinkronisasi iCloud otomatis"],
        "app_store_btn": "Unduh di App Store (Gratis)", "app_more_btn": "Lihat semua fitur →",
        "log_k": "RIWAYAT VERSI", "log_h": "Pembaruan terbaru", "log_all": "Semua riwayat versi →",
        "x_k": "X", "x_h": "SCP Spotlight Harian", "x_p": "Pilihan SCP harian yang dikurasi dari situs resmi di seluruh dunia.", "x_cta": "Ikuti @SCPdocs ↗",
    },
}


def _changelog_rows(lang: str, limit: int = 2) -> str:
    from changelog_page import published_versions

    rows = []
    for entry in published_versions()[:limit]:
        notes = entry["notes"].get(lang) or entry["notes"]["en"]
        items = "".join(f"<li>{escape(line)}</li>" for line in notes)
        rows.append(
            f'<div class="v3-log-row"><div><strong>{escape(entry["version"])}</strong>'
            f'<time datetime="{escape(entry["date"])}">{escape(entry["date"])}</time></div>'
            f"<ul>{items}</ul></div>"
        )
    return "\n".join(rows)


def build_ja_body(g) -> str:
    from fresh_feed_ui import render_fresh_feed_section

    app_store = g["APP_STORE_URL"]
    mid_ad = g["ad_slot_html"]("mid", variant="banner", name="本文間・横長広告", size="レスポンシブ横長", aria_label="広告")
    bottom_ad = g["ad_slot_html"]("bottom", variant="banner", name="フッター直前・横長広告", size="レスポンシブ横長", aria_label="広告")
    fresh_feed = render_fresh_feed_section("ja")
    return f"""
    <main class="main-pad home-v3">
      <section class="v3-hero" aria-labelledby="hero-title">
        <p class="v3-kicker">SEARCH · 24,000+ SCP REPORTS</p>
        <h1 id="hero-title" class="v3-title">世界中のSCP報告書を<br />番号・タグ・気分で探す</h1>
        <p class="v3-lede">各国の公式サイトにある24,000本以上の報告書を横断して探せます。見つけた記事は公式サイトで、またはSCP docsアプリで読めます。</p>
        <form class="v3-search" action="discover-ja.html" method="get" role="search">
          <label class="visually-hidden" for="home-catalog-query">SCP記事を検索</label>
          <input id="home-catalog-query" name="q" type="search" placeholder="番号・タイトル・タグ（例：173、ミーム）" autocomplete="off" />
          <button type="submit">検索</button>
        </form>
        <div class="v3-chips" aria-label="よく使う絞り込み">
          <a href="discover-ja.html?mode=popular">#高評価</a><a href="discover-ja.html?mode=short">#短く読める</a>
          <a href="discover-ja.html?kind=Tale">#Tale</a><a href="discover-ja.html?kind=Canon">#カノン</a><a href="discover-ja.html?kind=GoI">#要注意団体</a>
        </div>
        <p class="v3-apphint">iOSアプリもあります。<a href="#app">アプリを見る ↓</a></p>
      </section>

      <section class="v3-section" aria-labelledby="tools-title">
        <p class="v3-kicker">このサイトでできること</p>
        <h2 id="tools-title" class="v3-h2">4つの方法でSCPを探せます</h2>
        <div class="v3-tools">
          <a class="v3-tool" href="discover-ja.html"><b>条件で探す</b><span>タグ、オブジェクトクラス、長さ、評価で絞り込み</span><i>記事を探す →</i></a>
          <a class="v3-tool" href="recommend-ja.html"><b>おすすめ診断</b><span>3つの質問に答えると、合いそうな3本を出します</span><i>診断する →</i></a>
          <a class="v3-tool" href="reading-ja.html"><b>テーマで読む</b><span>ホラー、短編、SFなど、気分に合う一覧から選ぶ</span><i>テーマを見る →</i></a>
          <a class="v3-tool" href="links-ja.html"><b>解説リンク集</b><span>記事ごとの解説ページや動画を2,300件以上</span><i>解説を探す →</i></a>
        </div>
      </section>

{fresh_feed}
      {mid_ad}

      <section class="v3-section v3-about" aria-labelledby="about-title">
        <div><p class="v3-kicker">はじめての方へ</p><h2 id="about-title" class="v3-h2">SCPってなに？</h2></div>
        <div>
          <p>SCP財団は、異常な物体や現象を「確保・収容・保護」する架空の組織を舞台にした共同創作です。世界中の書き手が、報告書の形で作品を書いて公開しています。</p>
          <p>まずは「おすすめ診断」か「#高評価」から読んでみるのがおすすめです。</p>
          <div class="v3-guide-links" aria-label="SCP入門ガイド">
            <a href="guide-classes-ja.html">オブジェクトクラス一覧 →</a>
            <a href="guide-glossary-ja.html">SCP用語集・初心者ガイド →</a>
            <a href="guide-goi-ja.html">要注意団体（GoI）一覧 →</a>
          </div>
          <p class="v3-note">作品は CC BY-SA 3.0 で公開されています。本文・著者・ライセンスは各提供元サイト（公式サイト）が正本です。</p>
        </div>
      </section>

      <section id="app" class="v3-app" aria-labelledby="app-title">
        <div>
          <p class="v3-kicker">SCP DOCS APP · iPhone / iPad · 無料</p>
          <h2 id="app-title" class="v3-h2">SCP docs の iOS アプリもぜひお試しください</h2>
          <p>iPhone・iPadで、世界中のSCP報告書を同じ見やすい形で読めます。</p>
          <ul>
            <li>どの支部の記事も同じ見やすいレイアウトで表示</li>
            <li>続きから読む、お気に入り、後で読む</li>
            <li>海外支部の記事も日本語に翻訳して読める</li>
            <li>アカウント登録なし、iCloudで自動同期</li>
          </ul>
          <div class="v3-app-cta">
            <a class="v3-store" href="{app_store}" target="_blank" rel="noopener noreferrer">App Storeで入手（無料）</a>
            <a class="v3-more" href="features-ja.html">アプリの機能を詳しく見る →</a>
          </div>
        </div>
        <div class="v3-phones" aria-hidden="true">
          <img class="p1" src="assets/images/home-ja.png" alt="" width="600" height="1304" loading="lazy" />
          <img class="p2" src="assets/images/reader-ja.png" alt="" width="600" height="1304" loading="lazy" />
        </div>
      </section>

      <section class="v3-section v3-side" aria-label="更新履歴とX">
        <div>
          <p class="v3-kicker">更新履歴</p>
          <h2 class="v3-h3">最近のアップデート</h2>
          <div class="v3-log">
{_changelog_rows("ja")}
          </div>
          <p><a href="changelog-ja.html">すべての更新履歴 →</a></p>
        </div>
        <div>
          <p class="v3-kicker">X</p>
          <h2 class="v3-h3">毎日のSCP Spotlight</h2>
          <div class="v3-xcard"><p>世界中の公式サイトから選んだSCPを毎日紹介しています。</p>
            <a href="{g['X_URL']}" target="_blank" rel="noopener noreferrer">@SCPdocs をフォロー ↗</a></div>
        </div>
      </section>
      {bottom_ad}
    </main>"""


def build_locale_body(lang: str, g) -> str:
    if lang == "ja":
        return build_ja_body(g)
    from fresh_feed_ui import render_fresh_feed_section

    c = HOME_V3_COPY[lang]
    f = escape
    pf = g["page_file"]
    discover_href = pf("discover", lang)
    recommend_href = pf("recommend", lang)
    reading_href = pf("reading", lang)
    links_href = pf("links", lang)
    features_href = pf("features", lang)
    changelog_href = pf("changelog", lang)
    app_store = g["APP_STORE_URL"]
    mid_ad = g["ad_slot_html"]("mid", variant="banner", name="In-Content Ad", size="Responsive Horizontal", aria_label="Advertisement")
    bottom_ad = g["ad_slot_html"]("bottom", variant="banner", name="Footer Ad", size="Responsive Horizontal", aria_label="Advertisement")
    fresh_feed = render_fresh_feed_section(lang)
    chips_html = "".join(f'<a href="{discover_href}{qs}">{f(lbl)}</a>' for qs, lbl in c["chips"])
    bullets_html = "\n".join(f"            <li>{f(item)}</li>" for item in c["app_li"])
    home_shot = g["screenshot_path"](lang, "home")
    reader_shot = g["screenshot_path"](lang, "reader")
    t1, t2, t3, t4 = c["t1"], c["t2"], c["t3"], c["t4"]
    return f"""
    <main class="main-pad home-v3">
      <section class="v3-hero" aria-labelledby="hero-title">
        <p class="v3-kicker">{f(c['kicker'])}</p>
        <h1 id="hero-title" class="v3-title">{c['title']}</h1>
        <p class="v3-lede">{f(c['lede'])}</p>
        <form class="v3-search" action="{discover_href}" method="get" role="search">
          <label class="visually-hidden" for="home-catalog-query">{f(c['search_lbl'])}</label>
          <input id="home-catalog-query" name="q" type="search" placeholder="{f(c['search_ph'])}" autocomplete="off" />
          <button type="submit">{f(c['search_btn'])}</button>
        </form>
        <div class="v3-chips" aria-label="{f(c['search_lbl'])}">
          {chips_html}
        </div>
        <p class="v3-apphint">{f(c['app_hint'])} <a href="#app">{f(c['app_hint_link'])}</a></p>
      </section>

      <section class="v3-section" aria-labelledby="tools-title">
        <p class="v3-kicker">{f(c['tools_k'])}</p>
        <h2 id="tools-title" class="v3-h2">{f(c['tools_h'])}</h2>
        <div class="v3-tools">
          <a class="v3-tool" href="{discover_href}"><b>{f(t1[0])}</b><span>{f(t1[1])}</span><i>{f(t1[2])}</i></a>
          <a class="v3-tool" href="{recommend_href}"><b>{f(t2[0])}</b><span>{f(t2[1])}</span><i>{f(t2[2])}</i></a>
          <a class="v3-tool" href="{reading_href}"><b>{f(t3[0])}</b><span>{f(t3[1])}</span><i>{f(t3[2])}</i></a>
          <a class="v3-tool" href="{links_href}"><b>{f(t4[0])}</b><span>{f(t4[1])}</span><i>{f(t4[2])}</i></a>
        </div>
      </section>

{fresh_feed}
      {mid_ad}

      <section class="v3-section v3-about" aria-labelledby="about-title">
        <div><p class="v3-kicker">{f(c['about_k'])}</p><h2 id="about-title" class="v3-h2">{f(c['about_h'])}</h2></div>
        <div>
          <p>{f(c['about_p1'])}</p>
          <p>{f(c['about_p2'])}</p>
{('          <div class="v3-guide-links" aria-label="SCP Reference Guides"><a href="guide-classes.html">Object Classes Guide →</a><a href="guide-glossary.html">SCP Glossary &amp; Guide →</a><a href="guide-goi.html">Groups of Interest (GoI) →</a></div>' if lang == "en" else "")}
          <p class="v3-note">{f(c['about_note'])}</p>
        </div>
      </section>

      <section id="app" class="v3-app" aria-labelledby="app-title">
        <div>
          <p class="v3-kicker">{f(c['app_k'])}</p>
          <h2 id="app-title" class="v3-h2">{f(c['app_h'])}</h2>
          <p>{f(c['app_p'])}</p>
          <ul>
{bullets_html}
          </ul>
          <div class="v3-app-cta">
            <a class="v3-store" href="{app_store}" target="_blank" rel="noopener noreferrer">{f(c['app_store_btn'])}</a>
            <a class="v3-more" href="{features_href}">{f(c['app_more_btn'])}</a>
          </div>
        </div>
        <div class="v3-phones" aria-hidden="true">
          <img class="p1" src="{home_shot}" alt="" width="600" height="1304" loading="lazy" />
          <img class="p2" src="{reader_shot}" alt="" width="600" height="1304" loading="lazy" />
        </div>
      </section>

      <section class="v3-section v3-side" aria-label="{f(c['log_h'])}">
        <div>
          <p class="v3-kicker">{f(c['log_k'])}</p>
          <h2 class="v3-h3">{f(c['log_h'])}</h2>
          <div class="v3-log">
{_changelog_rows(lang)}
          </div>
          <p><a href="{changelog_href}">{f(c['log_all'])}</a></p>
        </div>
        <div>
          <p class="v3-kicker">{f(c['x_k'])}</p>
          <h2 class="v3-h3">{f(c['x_h'])}</h2>
          <div class="v3-xcard"><p>{f(c['x_p'])}</p>
            <a href="{g['X_URL']}" target="_blank" rel="noopener noreferrer">{f(c['x_cta'])}</a></div>
        </div>
      </section>
      {bottom_ad}
    </main>"""


HOME_V3_SEO_META: dict[str, tuple[str, str]] = {
    "en": ("SCP Docs — Search 24,000+ SCP Reports, Picks & Guides", "Search 24,000+ SCP reports from official sites worldwide by number, tag, or mood. Includes 3-question picker, themed lists, explainer links, and the iOS app."),
    "fr": ("SCP Docs — Recherche, sélections et guides SCP", "Explorez plus de 24 000 rapports SCP des sites officiels : recherche par tag, quiz en 3 questions, sélections par thème, liens d'explication et app iOS."),
    "ru": ("SCP Docs — Поиск, подборки и разборы статей SCP", "Ищите более 24 000 статей SCP с официальных сайтов мира по номеру, тегам и настроению: подбор за 3 вопроса, разборы и приложение для iOS."),
    "ko": ("SCP Docs — SCP 보고서 검색·추천·해설 가이드", "전 세계 공식 사이트의 24,000편 이상 SCP 보고서를 번호·태그·분위기로 검색하세요. 3문 추천 진단, 테마별 목록, 나무위키 해설 링크, iOS 앱 지원."),
    "es": ("SCP Docs — Búsqueda, selecciones y guías SCP", "Explora más de 24.000 informes SCP de sitios oficiales: búsqueda por etiquetas, test de 3 preguntas, colecciones temáticas, enlaces de explicación y app iOS."),
    "pl": ("SCP Docs — Wyszukiwarka, polecenia i przewodniki SCP", "Przeszukuj ponad 24 000 raportów SCP z oficjalnych stron świata: filtry tagów, quiz 3 pytań, kolekcje tematyczne, linki do omówień i aplikacja iOS."),
    "cs": ("SCP Docs — Vyhledávání, výběry a průvodci SCP", "Prohledávejte přes 24 000 zpráv SCP z oficiálních stránek světa podle čísla, štítků a nálady. Výběr ve 3 otázkách, tematické seznamy, rozbory a iOS aplikace."),
    "de": ("SCP Docs — SCP-Berichte suchen, finden & verstehen", "Durchsuche über 24.000 SCP-Berichte offizieller Seiten weltweit nach Nummer, Tag oder Stimmung — mit 3-Fragen-Finder, Themenlisten, Erklär-Links und iOS-App."),
    "it": ("SCP Docs — Ricerca, selezioni e guide ai file SCP", "Esplora oltre 24.000 rapporti SCP dai siti ufficiali nel mondo: ricerca per tag, quiz in 3 domande, raccolte tematiche, link di spiegazione e app iOS."),
    "pt-BR": ("SCP Docs — Busca, seleções e guias de relatórios SCP", "Pesquise mais de 24.000 relatórios SCP de sites oficiais: busca por tags, quiz em 3 perguntas, coleções temáticas, links de explicação e app para iOS."),
    "th": ("SCP Docs — ค้นหา แนะนำ และคู่มือรายงาน SCP", "ค้นหารายงาน SCP กว่า 24,000 เรื่องจากเว็บไซต์ทางการทั่วโลก ตามรหัส แท็ก หรืออารมณ์ พร้อมสุ่มแนะนำ 3 ข้อ ลิสต์ตามธีม ลิงก์อธิบาย และแอป iOS"),
    "vi": ("SCP Docs — Tìm kiếm, gợi ý và hướng dẫn hồ sơ SCP", "Khám phá hơn 24.000 hồ sơ SCP từ các trang chính thức toàn cầu theo mã số, thẻ và cảm xúc: gợi ý 3 câu hỏi, danh sách chủ đề, liên kết giải thích và ứng dụng iOS."),
    "zh-Hans": ("SCP Docs — SCP 报告检索、3题推荐与解说指南", "按编号、标签与氛围检索全球官方站点的 24,000+ 篇 SCP 报告，提供 3 题推荐测试、主题书单、萌娘百科等解说导航与 iOS 客户端。"),
    "zh-Hant": ("SCP Docs — SCP 報告搜尋、3題推薦與解說指南", "依編號、標籤與氛圍搜尋全球官方網站的 24,000+ 篇 SCP 報告，提供 3 題推薦測試、主題書單、萌娘百科等解說導覽與 iOS App。"),
    "tr": ("SCP Docs — SCP Raporları Arama, Seçki ve Rehber", "Dünya genelindeki resmi sitelerden 24.000'den fazla SCP raporunu numara, etiket veya havaya göre arayın: 3 soruda seçici, temalı listeler, rehber bağlantıları ve iOS uygulaması."),
    "id": ("SCP Docs — Pencarian, Pilihan & Panduan Laporan SCP", "Jelajahi 24.000+ laporan SCP dari situs resmi dunia lewat nomor, tag, atau suasana: kuis 3 pertanyaan, koleksi bertema, tautan penjelasan, dan aplikasi iOS."),
}


def install(g) -> None:
    for lang in HOME_V3_LANGS:
        if lang in g["INDEX"]:
            g["INDEX"][lang]["body"] = build_locale_body(lang, g)
            if lang in HOME_V3_SEO_META:
                g["INDEX"][lang]["title"], g["INDEX"][lang]["description"] = HOME_V3_SEO_META[lang]
