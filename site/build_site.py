#!/usr/bin/env python3
"""Генератор сайта-каталога ChainScout: catalog.json -> статические страницы на 5 языках.

Запуск:
    python3 build_site.py                       # результат в dist/
    python3 build_site.py --out /tmp/preview --bot-username my_bot

Только стандартная библиотека Python 3.9+. Данные берутся из catalog.json
(тот же файл, что использует Telegram-бот), тексты категорий и уровней из locales.py.
"""
from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import re
import shutil
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
from guides import GUIDE_UI, GUIDES, SECTION_GUIDES  # noqa: E402
from sections import SEC, SECTIONS  # noqa: E402
from checker import CHECK_JS, CHECK_UI  # noqa: E402
from locales import HREFLANG_LANGS, HTML_LANG, LANGS, STRINGS, lang_attrs  # noqa: E402
from prelanding import PRE  # noqa: E402
from i18n_extend import extend  # noqa: E402
from howto import HOWTO, HOWTO_UI  # noqa: E402
from exchanges import EXCHANGES, TAGS as EX_TAGS, UI as EX_UI  # noqa: E402

DEFAULT_BASE = "https://example.com"
# Порядок разделов: сначала безопасность, потом всё остальное от простого к сложному.
ORDER = ["safety", "market", "research", "sentiment", "onchain"]
LEVEL_DOTS = {"beginner": 1, "intermediate": 2, "advanced": 3}
OG_LOCALE = {"en": "en_US", "fr": "fr_FR", "id": "id_ID", "vi": "vi_VN", "sw": "sw_KE", "hi": "hi_IN", "tr": "tr_TR", "simple": "en_US"}

# --------------------------------------------------------------------------- тексты сайта
SITE = {
    "en": {
        "title": "{name}: AI and data tools for crypto research",
        "description": "A beginner-friendly directory of AI-powered and data tools for researching crypto: scam checks, prices, on-chain data, news sentiment. Information only, no trading signals.",
        "h1": "What do you want to check?",
        "lede": "Pick a question and see the tools that answer it. This site gives information only, never buy or sell signals.",
        "search_label": "Search tools",
        "search_ph": "Search by name or topic",
        "no_results": "No tool matches that search. Try a shorter word.",
        "start_here": "Start here",
        "tools_one": "1 tool",
        "tools_many": "{n} tools",
        "open": "Open {tool}",
        "new_tab": " (opens in a new tab)",
        "partner": "Partner link",
        "checked_on": "Checked {date}",
        "skip": "Skip to content",
        "lang_label": "Language",
        "q": {
            "safety": "Is this token or link safe?",
            "market": "What is it worth right now?",
            "research": "What is this project really about?",
            "sentiment": "What is everyone saying?",
            "onchain": "What are big wallets doing?",
        },
        "safety_title": "Before you use any crypto tool",
        "tips": [
            "Never share your seed phrase or private keys. No real tool, support agent or admin will ask for them.",
            "Nobody can promise a profit. Be careful with anyone who does, even in a friendly chat.",
            "Open tools by typing the address yourself or from this list. Fake sites copy real ones.",
            "Try a free plan first, and check the price on the official site before you pay.",
        ],
        "join_title": "Hear about new tools",
        "join_text": "Short updates when we add or change a tool. Unsubscribe any time.",
        "tg_button": "Open the Telegram bot",
        "email_label": "Email address",
        "email_button": "Subscribe",
        "disclosure_title": "How this site works",
        "disclosure": "This is an independent directory. Some links are partner links, and we may earn a commission if you sign up, at no extra cost to you. Partner and sponsored listings are marked. Prices and free plans change, so check each official site. Nothing here is financial advice, and crypto is high-risk.",
        "not_found": "Page not found",
        "not_found_text": "Choose a language to go back to the directory.",
    },
    "fr": {
        "title": "{name} : outils d'IA et de données pour la recherche crypto",
        "description": "Un annuaire accessible aux débutants d'outils d'IA et de données pour la recherche crypto : anti-arnaque, prix, données on-chain, sentiment. Information uniquement, aucun signal de trading.",
        "h1": "Que voulez-vous vérifier ?",
        "lede": "Choisissez une question et découvrez les outils qui y répondent. Ce site donne uniquement des informations, jamais de signaux d'achat ou de vente.",
        "search_label": "Rechercher un outil",
        "search_ph": "Nom ou sujet",
        "no_results": "Aucun outil ne correspond. Essayez un mot plus court.",
        "start_here": "Commencez ici",
        "tools_one": "1 outil",
        "tools_many": "{n} outils",
        "open": "Ouvrir {tool}",
        "new_tab": " (s'ouvre dans un nouvel onglet)",
        "partner": "Lien partenaire",
        "checked_on": "Vérifié le {date}",
        "skip": "Aller au contenu",
        "lang_label": "Langue",
        "q": {
            "safety": "Ce token ou ce lien est-il sûr ?",
            "market": "Combien ça vaut en ce moment ?",
            "research": "De quoi parle vraiment ce projet ?",
            "sentiment": "Que dit tout le monde ?",
            "onchain": "Que font les gros portefeuilles ?",
        },
        "safety_title": "Avant d'utiliser un outil crypto",
        "tips": [
            "Ne communiquez jamais votre phrase secrète ni vos clés privées. Aucun vrai outil, support ou administrateur ne les demandera.",
            "Personne ne peut promettre un gain. Méfiez-vous de quiconque le fait, même dans une conversation amicale.",
            "Ouvrez les outils en tapant l'adresse vous-même ou depuis cette liste. Les faux sites imitent les vrais.",
            "Essayez d'abord une offre gratuite et vérifiez le prix sur le site officiel avant de payer.",
        ],
        "join_title": "Soyez prévenu des nouveaux outils",
        "join_text": "De courtes nouvelles quand nous ajoutons ou modifions un outil. Désabonnement à tout moment.",
        "tg_button": "Ouvrir le bot Telegram",
        "email_label": "Adresse e-mail",
        "email_button": "S'abonner",
        "disclosure_title": "Comment fonctionne ce site",
        "disclosure": "Ceci est un annuaire indépendant. Certains liens sont des liens partenaires, et nous pouvons recevoir une commission si vous vous inscrivez, sans frais supplémentaires pour vous. Les fiches partenaires et sponsorisées sont signalées. Les tarifs et offres gratuites changent : vérifiez chaque site officiel. Rien ici n'est un conseil financier, et les cryptos sont très risquées.",
        "not_found": "Page introuvable",
        "not_found_text": "Choisissez une langue pour revenir à l'annuaire.",
    },
    "id": {
        "title": "{name}: alat AI dan data untuk riset kripto",
        "description": "Direktori ramah pemula untuk alat AI dan data riset kripto: cek penipuan, harga, data on-chain, sentimen berita. Hanya informasi, tanpa sinyal trading.",
        "h1": "Apa yang ingin Anda periksa?",
        "lede": "Pilih pertanyaan dan lihat alat yang menjawabnya. Situs ini hanya memberi informasi, tidak pernah sinyal beli atau jual.",
        "search_label": "Cari alat",
        "search_ph": "Cari nama atau topik",
        "no_results": "Tidak ada alat yang cocok. Coba kata yang lebih pendek.",
        "start_here": "Mulai dari sini",
        "tools_one": "1 alat",
        "tools_many": "{n} alat",
        "open": "Buka {tool}",
        "new_tab": " (terbuka di tab baru)",
        "partner": "Tautan mitra",
        "checked_on": "Dicek {date}",
        "skip": "Langsung ke konten",
        "lang_label": "Bahasa",
        "q": {
            "safety": "Apakah token atau tautan ini aman?",
            "market": "Berapa harganya sekarang?",
            "research": "Proyek ini sebenarnya tentang apa?",
            "sentiment": "Apa kata orang-orang?",
            "onchain": "Apa yang dilakukan dompet besar?",
        },
        "safety_title": "Sebelum memakai alat kripto apa pun",
        "tips": [
            "Jangan pernah membagikan seed phrase atau private key. Alat, tim dukungan, atau admin yang asli tidak akan memintanya.",
            "Tidak ada yang bisa menjanjikan keuntungan. Waspadai siapa pun yang menjanjikannya, bahkan dalam obrolan yang ramah.",
            "Buka alat dengan mengetik alamatnya sendiri atau dari daftar ini. Situs palsu meniru situs asli.",
            "Coba paket gratis dulu dan cek harga di situs resmi sebelum membayar.",
        ],
        "join_title": "Dapatkan kabar alat baru",
        "join_text": "Kabar singkat saat kami menambah atau mengubah alat. Berhenti kapan saja.",
        "tg_button": "Buka bot Telegram",
        "email_label": "Alamat email",
        "email_button": "Berlangganan",
        "disclosure_title": "Cara kerja situs ini",
        "disclosure": "Ini adalah direktori independen. Sebagian tautan adalah tautan mitra, dan kami bisa mendapat komisi jika Anda mendaftar, tanpa biaya tambahan bagi Anda. Daftar mitra dan sponsor ditandai. Harga dan paket gratis bisa berubah, jadi cek setiap situs resmi. Tidak ada yang di sini merupakan nasihat keuangan, dan kripto berisiko tinggi.",
        "not_found": "Halaman tidak ditemukan",
        "not_found_text": "Pilih bahasa untuk kembali ke direktori.",
    },
    "vi": {
        "title": "{name}: công cụ AI và dữ liệu để nghiên cứu tiền mã hóa",
        "description": "Danh mục thân thiện với người mới về công cụ AI và dữ liệu để nghiên cứu tiền mã hóa: kiểm tra lừa đảo, giá, dữ liệu on-chain, tâm lý tin tức. Chỉ là thông tin, không có tín hiệu giao dịch.",
        "h1": "Bạn muốn kiểm tra điều gì?",
        "lede": "Chọn một câu hỏi và xem các công cụ trả lời nó. Trang này chỉ cung cấp thông tin, không bao giờ đưa tín hiệu mua hoặc bán.",
        "search_label": "Tìm công cụ",
        "search_ph": "Tên hoặc chủ đề",
        "no_results": "Không có công cụ phù hợp. Hãy thử từ ngắn hơn.",
        "start_here": "Bắt đầu từ đây",
        "tools_one": "1 công cụ",
        "tools_many": "{n} công cụ",
        "open": "Mở {tool}",
        "new_tab": " (mở trong tab mới)",
        "partner": "Liên kết đối tác",
        "checked_on": "Đã kiểm tra {date}",
        "skip": "Bỏ qua đến nội dung",
        "lang_label": "Ngôn ngữ",
        "q": {
            "safety": "Token hoặc liên kết này có an toàn không?",
            "market": "Bây giờ nó có giá bao nhiêu?",
            "research": "Dự án này thật sự là gì?",
            "sentiment": "Mọi người đang nói gì?",
            "onchain": "Ví lớn đang làm gì?",
        },
        "safety_title": "Trước khi dùng bất kỳ công cụ crypto nào",
        "tips": [
            "Không bao giờ chia sẻ cụm từ khôi phục (seed phrase) hoặc khóa riêng. Công cụ, bộ phận hỗ trợ hay quản trị viên thật sẽ không hỏi.",
            "Không ai có thể hứa chắc có lợi nhuận. Hãy cẩn thận với người nào hứa vậy, kể cả trong cuộc trò chuyện thân thiện.",
            "Hãy tự gõ địa chỉ hoặc mở từ danh sách này. Trang giả thường sao chép trang thật.",
            "Dùng thử gói miễn phí trước và kiểm tra giá trên trang chính thức trước khi trả tiền.",
        ],
        "join_title": "Nhận tin về công cụ mới",
        "join_text": "Bản tin ngắn khi chúng mình thêm hoặc thay đổi công cụ. Hủy bất cứ lúc nào.",
        "tg_button": "Mở bot Telegram",
        "email_label": "Địa chỉ email",
        "email_button": "Đăng ký",
        "disclosure_title": "Cách trang này hoạt động",
        "disclosure": "Đây là danh mục độc lập. Một số liên kết là liên kết đối tác, và chúng mình có thể nhận hoa hồng nếu bạn đăng ký, bạn không phải trả thêm. Mục đối tác và tài trợ đều được đánh dấu. Giá và gói miễn phí có thể thay đổi, hãy kiểm tra từng trang chính thức. Không nội dung nào ở đây là lời khuyên tài chính, và tiền mã hóa có rủi ro cao.",
        "not_found": "Không tìm thấy trang",
        "not_found_text": "Chọn một ngôn ngữ để quay lại danh mục.",
    },
    "sw": {
        "title": "{name}: zana za AI na data za utafiti wa crypto",
        "description": "Orodha rafiki kwa wanaoanza ya zana za AI na data za kutafiti crypto: ukaguzi wa ulaghai, bei, data za on-chain, hisia za habari. Taarifa tu, hakuna ishara za biashara.",
        "h1": "Unataka kukagua nini?",
        "lede": "Chagua swali uone zana zinazolijibu. Tovuti hii inatoa taarifa tu, haitoi kamwe ishara za kununua au kuuza.",
        "search_label": "Tafuta zana",
        "search_ph": "Jina au mada",
        "no_results": "Hakuna zana inayolingana. Jaribu neno fupi zaidi.",
        "start_here": "Anzia hapa",
        "tools_one": "zana 1",
        "tools_many": "zana {n}",
        "open": "Fungua {tool}",
        "new_tab": " (inafunguka kwenye kichupo kipya)",
        "partner": "Kiungo cha mshirika",
        "checked_on": "Imekaguliwa {date}",
        "skip": "Ruka hadi maudhui",
        "lang_label": "Lugha",
        "q": {
            "safety": "Je, tokeni au kiungo hiki ni salama?",
            "market": "Thamani yake sasa ni kiasi gani?",
            "research": "Mradi huu unahusu nini hasa?",
            "sentiment": "Watu wanasema nini?",
            "onchain": "Pochi kubwa zinafanya nini?",
        },
        "safety_title": "Kabla ya kutumia zana yoyote ya crypto",
        "tips": [
            "Usishiriki kamwe seed phrase au funguo za siri. Zana halisi, msaada au msimamizi hawataziomba.",
            "Hakuna anayeweza kuahidi faida. Kuwa mwangalifu na yeyote anayeahidi, hata kwenye mazungumzo ya kirafiki.",
            "Fungua zana kwa kuandika anwani mwenyewe au kutoka orodha hii. Tovuti bandia hunakili za kweli.",
            "Jaribu mpango wa bure kwanza na angalia bei kwenye tovuti rasmi kabla ya kulipa.",
        ],
        "join_title": "Pata habari za zana mpya",
        "join_text": "Habari fupi tunapoongeza au kubadilisha zana. Jiondoe wakati wowote.",
        "tg_button": "Fungua bot ya Telegram",
        "email_label": "Barua pepe",
        "email_button": "Jiunge",
        "disclosure_title": "Jinsi tovuti hii inavyofanya kazi",
        "disclosure": "Hii ni orodha huru. Baadhi ya viungo ni vya washirika, na tunaweza kupata kamisheni ukijisajili, bila gharama ya ziada kwako. Orodha za washirika na zilizodhaminiwa zimewekwa alama. Bei na mipango ya bure hubadilika, kwa hiyo angalia kila tovuti rasmi. Hakuna kilicho hapa ni ushauri wa kifedha, na crypto ina hatari kubwa.",
        "not_found": "Ukurasa haupatikani",
        "not_found_text": "Chagua lugha ili kurudi kwenye orodha.",
    },    "simple": {
        "title": "{name}: AI and data tools to research crypto",
        "description": "An easy directory of AI and data tools for crypto research. Check scams, prices, on-chain data and news mood. Information only, no trading signals.",
        "h1": "What do you want to check?",
        "lede": "Pick a question. See the tools that answer it. This site gives information only. It never gives buy or sell signals.",
        "search_label": "Search tools",
        "search_ph": "Search by name or topic",
        "no_results": "No tool matches your search. Try a shorter word.",
        "start_here": "Start here",
        "tools_one": "1 tool",
        "tools_many": "{n} tools",
        "open": "Open {tool}",
        "new_tab": " (opens in a new tab)",
        "partner": "Partner link",
        "checked_on": "Checked {date}",
        "skip": "Skip to content",
        "lang_label": "Language",
        "q": {
            "safety": "Is this token or link safe?",
            "market": "What is it worth right now?",
            "research": "What is this project about?",
            "sentiment": "What are people saying?",
            "onchain": "What are big wallets doing?",
        },
        "safety_title": "Before you use any crypto tool",
        "tips": [
            "Never share your seed phrase or private keys. No real tool, support agent or admin will ask for them.",
            "Nobody can promise a profit. Be careful with anyone who does, even in a friendly chat.",
            "Type the address yourself, or open tools from this list. Fake sites copy real ones.",
            "Try a free plan first. Check the price on the official site before you pay.",
        ],
        "join_title": "Hear about new tools",
        "join_text": "Get short news when we add or change a tool. You can stop at any time.",
        "tg_button": "Open the Telegram bot",
        "email_label": "Email address",
        "email_button": "Subscribe",
        "disclosure_title": "How this site works",
        "disclosure": "This is an independent directory. Some links are partner links. We may earn a fee if you sign up. It costs you nothing extra. Partner and sponsored listings are marked. Prices and free plans change, so check each official site. Nothing here is financial advice. Crypto is high-risk.",
        "not_found": "Page not found",
        "not_found_text": "Choose a language to go back to the directory.",
    },

}

extend(SITE)

# --------------------------------------------------------------------------- оформление
CSS = """
:root{color-scheme:light;--paper:#fff;--surface:rgba(255,255,255,.93);--ink:#101733;--muted:#4b5678;--line:#d9e0ef;--hover:#e8eefb;--btn-bg:#0b7a6c;--btn-fg:#fff;--ring:#0b7a6c;--focus:#b45309;--mark:#d97706;--mark-bg:#fff2cc;--mark-ink:#5c3f00}
.coins{position:absolute;top:5.5rem;right:0;z-index:-1;width:15rem;height:15rem;pointer-events:none;opacity:.6}@media (max-width:760px){.coins{opacity:.22}}
.coins svg{position:absolute}
@media (prefers-reduced-motion:no-preference){.coins svg{animation:bob 7s ease-in-out infinite}.coins svg:nth-child(2){animation-delay:-2s}.coins svg:nth-child(3){animation-delay:-4s}.coins svg:nth-child(4){animation-delay:-5.5s}}
@keyframes bob{50%{transform:translateY(-10px)}}
.ticker{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 22px;padding:0;list-style:none}
.ticker a{display:inline-flex;align-items:center;gap:6px;min-height:36px;padding:4px 14px;border:1px solid var(--line);border-radius:999px;background:var(--surface);font-size:.85rem;color:var(--ink);text-decoration:none}
.ticker a:hover{border-color:var(--ring);background:var(--hover)}
.ticker b{display:inline-grid;place-items:center;min-width:24px;height:24px;padding:0 4px;border-radius:12px;color:#fff;font-size:.8rem;line-height:1}
*{box-sizing:border-box}
[hidden]{display:none!important}
html{-webkit-text-size-adjust:100%}
@media (prefers-reduced-motion:no-preference){html{scroll-behavior:smooth}}
body{margin:0;position:relative;overflow-x:hidden;background:#fff;color:var(--ink);font:17px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,"Noto Sans",sans-serif}
.wrap{position:relative}
.panel,.ask,.join{border:1px solid var(--line)}
a{color:inherit}
:focus-visible{outline:3px solid var(--focus);outline-offset:3px;border-radius:6px}
.wrap{max-width:50rem;margin:0 auto;padding:0 16px}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.skip{position:absolute;left:-999px;top:8px;z-index:10;padding:10px 14px;border-radius:8px;background:var(--btn-bg);color:var(--btn-fg)}
.skip:focus{left:16px}
.top{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:10px 20px;padding:18px 0 6px}
.brand{display:inline-flex;align-items:center;gap:10px;font-weight:800;font-size:1.15rem;letter-spacing:-.01em;text-decoration:none}
.logo{flex:none}
.langs{display:flex;flex-wrap:wrap;gap:2px}
.langs a{padding:6px 10px;border-radius:8px;font-size:.95rem;text-decoration:none;color:var(--muted)}
.langs a:hover{background:var(--hover);color:var(--ink)}
.langs a[aria-current]{background:var(--ink);color:var(--paper);font-weight:650}
h1{max-width:16ch;margin:44px 0 18px;font-size:clamp(2.5rem,9.5vw,4.75rem);line-height:1.02;letter-spacing:-.035em;font-weight:800;text-wrap:balance}
.lede{max-width:60ch;margin:0 0 26px;font-size:1.1rem;color:var(--muted)}
input[type=search],input[type=email]{width:100%;min-height:52px;padding:0 16px;border:2px solid var(--line);border-radius:12px;background:var(--surface);color:var(--ink);font:inherit}
input[type=search]:focus-visible,input[type=email]:focus-visible{border-color:var(--focus)}
.asks{display:grid;gap:10px;margin:22px 0 0;padding:0;list-style:none}
.ask{display:flex;align-items:center;justify-content:space-between;gap:14px;padding:16px 18px 16px 22px;border-radius:14px;background:var(--surface);box-shadow:inset 5px 0 0 var(--ring);font-size:1.2rem;font-weight:700;line-height:1.3;text-decoration:none}
.ask.first{box-shadow:inset 5px 0 0 var(--mark)}
.ask:hover{background:var(--hover)}
.ask small{flex:none;font-size:.9rem;font-weight:500;color:var(--muted)}
.start{display:block;width:max-content;margin-top:6px;padding:2px 8px;border-radius:6px;background:var(--mark-bg);color:var(--mark-ink);font-size:.8rem;font-weight:700}
.empty{margin:28px 0 0;color:var(--muted)}
section{margin-top:56px;scroll-margin-top:12px}
h2{max-width:24ch;margin:0 0 16px;font-size:clamp(1.55rem,5vw,2.1rem);line-height:1.15;letter-spacing:-.02em;font-weight:800;text-wrap:balance}
.panel{margin:0;padding:0;list-style:none;overflow:hidden;border-radius:18px;background:var(--surface)}
.tool{display:grid;gap:14px;padding:20px;border-top:1px solid var(--line)}
.tool:first-child{border-top:0}
.tool h3{margin:0;font-size:1.2rem;line-height:1.3;font-weight:750}
.tool p{max-width:60ch;margin:4px 0 0}
.tool .meta{display:flex;flex-wrap:wrap;align-items:center;gap:6px 18px;margin-top:10px;font-size:.9rem;color:var(--muted)}
.lvl{display:inline-flex;align-items:center;gap:8px}
.dots{display:inline-flex;gap:4px}
.dots i{display:block;width:11px;height:11px;border:2px solid var(--ring);border-radius:50%}
.dots i.on{background:var(--ring)}
.tag{display:inline-block;margin-left:8px;padding:1px 8px;border-radius:6px;background:var(--mark-bg);color:var(--mark-ink);font-size:.75rem;font-weight:700;vertical-align:middle}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:46px;padding:8px 18px;border:0;border-radius:10px;background:var(--btn-bg);color:var(--btn-fg);font:inherit;font-weight:650;line-height:1.25;text-align:center;text-decoration:none;cursor:pointer}
.btn:hover{filter:brightness(1.1)}
@media (min-width:640px){.tool{grid-template-columns:1fr auto;align-items:center;gap:24px}.tool .btn{min-width:13rem}}
.safe{padding-left:20px;border-left:5px solid var(--mark)}
.safe h2{font-size:clamp(1.3rem,4vw,1.6rem)}
.safe ul{max-width:60ch;margin:0;padding-left:1.2em}
.safe li+li{margin-top:10px}
.join{padding:24px 20px;border-radius:18px;background:var(--surface)}
.join h2{margin-bottom:8px}
.join p{max-width:56ch;margin:0 0 18px;color:var(--muted)}
.mail{display:grid;gap:10px;max-width:28rem;margin-top:18px}
.mail label{font-weight:650}
.fine{margin-top:56px;padding:24px 0 40px;border-top:1px solid var(--line);color:var(--muted);font-size:.9rem}
.fine h2{margin:0 0 8px;font-size:1rem;color:var(--ink)}
.fine p{max-width:68ch;margin:0 0 14px}
.tool h3 a{text-decoration-thickness:2px;text-underline-offset:3px}
.safe .more{max-width:60ch;margin:16px 0 0}
.g h1{max-width:22ch;margin:22px 0 18px;font-size:clamp(2rem,7.5vw,3.3rem);line-height:1.08}
.back{display:inline-block;margin-top:14px;padding:6px 0;color:var(--muted)}
.prose{max-width:60ch}
.prose .lead{margin:0 0 8px;font-size:1.15rem;color:var(--muted)}
.prose h2{max-width:none;margin:40px 0 12px;font-size:1.45rem}
.prose p{margin:0 0 16px}
.prose ul,.prose ol{margin:0;padding-left:1.35em}
.prose li+li{margin-top:12px}
.prose li::marker{color:var(--ring);font-weight:700}
.g .tools-box{max-width:none}
"""

CSS += """
.pre h1{max-width:20ch;font-size:clamp(2rem,8vw,3.6rem);margin-top:36px}
.pre h1,.pre-text{position:relative}
body.pre{--paper:#fff;--surface:#f6f8fc;--ink:#101733;--muted:#4b5678;--line:#d9e0ef;--hover:#e8eefb;--btn-bg:#0b7a6c;--btn-fg:#fff;--ring:#0b7a6c;--focus:#b45309;--mark:#d97706;--mark-bg:#fff2cc;--mark-ink:#5c3f00;color-scheme:light;background:#fff;position:relative;overflow-x:hidden}
.pre .coins{display:none}
main .checklist,.prose .checklist{list-style:none;padding:0;margin:0 0 1rem;max-width:none}.checklist li{margin:.5rem 0}.checklist label{display:flex;gap:.7rem;align-items:flex-start;padding:.7rem .9rem;border:1px solid var(--line);border-radius:12px;background:var(--surface);cursor:pointer}
.checklist input{width:1.3rem;height:1.3rem;flex:none;margin-top:.15rem;accent-color:var(--btn-bg)}.checklist input:checked+span{color:var(--muted);text-decoration:line-through}
.ck-form{display:grid;gap:.5rem;max-width:34rem;margin:0 0 .8rem}.ck-form label{font-weight:700}.ck-form select,.ck-form input{padding:.7rem .8rem;border:1px solid var(--line);border-radius:10px;font:inherit;background:#fff;color:var(--ink);min-width:0}.ck-form input{font-family:ui-monospace,monospace;font-size:.95rem}.ck-form .btn{justify-self:start;margin-top:.4rem}
.ck-note{color:var(--muted);font-size:.95rem;margin:.3rem 0}.ck-err{padding:.7rem .9rem;border-radius:10px;background:var(--surface);border:1px solid var(--line)}
.ck-sum,.ck-token,.ck-step{margin:1.2rem 0;padding:1rem 1.1rem;border:1px solid var(--line);border-radius:14px;background:var(--surface)}.ck-sum h2,.ck-token h2,.ck-step h2{margin:.1rem 0 .5rem;font-size:1.2rem}
.ck-sum.stop{border-color:#b42318;border-width:2px}.ck-sum.flag{border-color:#b45309;border-width:2px}.ck-sum.ok{border-color:#0b7a6c;border-width:2px}.ck-big{font-weight:700;font-size:1.1rem;margin:.2rem 0 .5rem}.ck-name{font-weight:700;font-size:1.15rem;margin:.2rem 0}
.ck-links a{margin-right:1rem}.ck-list{list-style:none;padding:0;margin:0}.ck-row{display:flex;gap:.7rem;align-items:flex-start;padding:.55rem 0;border-top:1px solid var(--line)}.ck-row:first-child{border-top:0}
.ck-badge{flex:none;min-width:5.6rem;text-align:center;padding:.15rem .5rem;border-radius:999px;font-size:.8rem;font-weight:800;border:1.5px solid currentColor}
.ck-row.ok .ck-badge{color:#0b7a6c}.ck-row.flag .ck-badge{color:#b45309}.ck-row.stop .ck-badge{color:#b42318;background:#fdecea}.ck-row.unknown .ck-badge{color:#4b5678}.ck-row.manual .ck-badge{color:#3a4a9a}
.ck-text{display:grid;gap:.15rem}.ck-why{color:var(--muted);font-size:.95rem}.ck-copy{margin:.5rem 0 1rem}
.cta-check.alt{background:#fff;color:var(--btn-bg);border:2px solid var(--btn-bg);margin-left:.4rem}
.menu{display:flex;flex-wrap:wrap;gap:.4rem;margin:0 0 1.2rem}.menu a{padding:.45rem .85rem;border:1px solid var(--line);border-radius:999px;background:var(--surface);color:var(--ink);text-decoration:none;font-weight:600;font-size:.95rem}.menu a:hover{background:var(--hover)}.menu a[aria-current=page]{background:var(--ink);color:#fff;border-color:var(--ink)}
.hubstart{margin:1rem 0 1.6rem}.hubtitle{margin:1.4rem 0 .8rem}.hub{list-style:none;padding:0;margin:0 0 2rem;display:grid;gap:.9rem;grid-template-columns:1fr}
@media (min-width:760px){.hub{grid-template-columns:1fr 1fr}}
.hub-card{display:block;height:100%;padding:1.1rem 1.2rem;border:1px solid var(--line);border-radius:16px;background:var(--surface);color:var(--ink);text-decoration:none}.hub-card:hover{background:var(--hover);border-color:var(--ring)}.hub-card h2{margin:0 0 .4rem;font-size:1.3rem}.hub-card p{margin:0 0 .6rem;color:var(--muted)}.hub-card span{font-size:.9rem;font-weight:700;color:var(--btn-bg)}
.cta-check{display:inline-block;margin:0 0 .9rem;padding:.7rem 1.1rem;border-radius:12px;background:var(--btn-bg);color:var(--btn-fg);font-weight:700;text-decoration:none}.cta-check:hover{filter:brightness(1.1)}
.checker{position:absolute;inset:0;z-index:-1;display:grid;grid-template-columns:1fr;grid-template-rows:repeat(var(--rows,3),1fr);align-items:center;pointer-events:none;overflow:hidden}
.checker i{-webkit-mask-image:radial-gradient(ellipse 62% 62% at 50% 50%,#000 30%,transparent 100%);mask-image:radial-gradient(ellipse 62% 62% at 50% 50%,#000 30%,transparent 100%);display:block;width:100%;aspect-ratio:4/3;background-size:cover;background-position:center;opacity:.25}
.checker i.c{background-size:contain;background-repeat:no-repeat;width:62%;justify-self:center;aspect-ratio:1}
.checker b.k{display:grid;place-items:center;width:6.5rem;height:6.5rem;border-radius:50%;color:#fff;font:700 3.4rem/1 system-ui,sans-serif;opacity:.25;margin:1.5rem;justify-self:end;box-shadow:inset 0 0 0 .5rem rgba(255,255,255,.35)}
.checker>*{grid-column:1}
@media (min-width:760px){
.checker{grid-template-columns:1fr 1fr}
.checker>*{grid-column:var(--col)}
.checker i.c{width:min(46%,300px);aspect-ratio:1;justify-self:var(--js);margin:0 1rem}
.checker i:not(.c){width:80%;justify-self:center}
.checker b.k{width:13.5rem;height:13.5rem;font-size:7.5rem;margin:2rem 1rem;justify-self:var(--js);box-shadow:inset 0 0 0 1rem rgba(255,255,255,.35)}
}
.pre h1{display:inline-block;padding:12px 18px;border-radius:16px;background:rgba(255,255,255,.9)}
.pre .pre-text,.pre .safe,.pre .panel,.pre .fine p{background:rgba(255,255,255,.9)}
.pre .pre-text{padding:18px 20px;border-radius:16px}
.pre .safe{padding:14px 20px;border-radius:0 16px 16px 0}
.pre .fine{border-top:0}
.pre .btn.alt{background:rgba(255,255,255,.94)}
.pre main>section>h2,.pre .brand{display:inline-block;padding:4px 12px;border-radius:10px;background:rgba(255,255,255,.9)}
.pre .fine p{display:inline-block;padding:8px 14px;border-radius:12px}
.pre-text{max-width:60ch;font-size:1.1rem}
.pre-text p{margin:0 0 18px}
.cta-row{display:flex;flex-wrap:wrap;gap:12px;margin:26px 0}
.btn.alt{background:transparent;color:var(--ink);border:2px solid var(--ring)}
.btn.alt:hover{background:var(--hover)}
.safe p{max-width:60ch;margin:0}
.how{margin-top:12px;max-width:60ch}
.how summary{cursor:pointer;font-weight:700;color:var(--ring);min-height:32px}
.how ol{margin:10px 0 0;padding-left:1.35em}
.how li+li{margin-top:8px}
.hnote{margin:10px 0 0;color:var(--muted);font-size:.92rem}
.coins{width:15rem;height:15rem}
.fx{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 16px}
.fx button{min-height:44px;padding:6px 16px;border:2px solid var(--line);border-radius:999px;background:var(--surface);color:var(--ink);font:inherit;font-weight:650;cursor:pointer}
.fx button[aria-pressed=true]{background:var(--btn-bg);color:var(--btn-fg);border-color:var(--btn-bg)}
.cc{display:inline-flex;flex-wrap:wrap;gap:6px;margin:10px 0 0;padding:0;list-style:none}
.cc li{padding:1px 8px;border:1px solid var(--line);border-radius:6px;font-size:.78rem;font-weight:700;color:var(--muted)}
.chips{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0 0;padding:0;list-style:none}
.chips li{padding:2px 9px;border-radius:999px;background:var(--hover);font-size:.8rem;color:var(--ink)}
.exfine{max-width:60ch;margin:0 0 16px;color:var(--muted)}
"""

SEARCH_JS = """
(function(){
  var q=document.getElementById('q');if(!q)return;
  var rows=[].slice.call(document.querySelectorAll('[data-tool]'));
  var groups=[].slice.call(document.querySelectorAll('[data-group]'));
  var asks=document.getElementById('asks'),empty=document.getElementById('empty'),gd=document.getElementById('guides');
  function norm(s){return s.toLowerCase().replace(/\\u0111/g,'d').normalize('NFD').replace(/[\\u0300-\\u036f]/g,'');}
  q.addEventListener('input',function(){
    var v=norm(q.value.trim()),shown=0;
    rows.forEach(function(r){var m=!v||r.getAttribute('data-search').indexOf(v)>-1;r.hidden=!m;if(m)shown++;});
    groups.forEach(function(g){g.hidden=!g.querySelector('[data-tool]:not([hidden])');});
    if(asks)asks.hidden=!!v;
    if(gd)gd.hidden=!!v;
    empty.hidden=shown>0;
  });
})();
"""


EX_JS = """
(function(){
  var b=[].slice.call(document.querySelectorAll('.fx button')),r=[].slice.call(document.querySelectorAll('[data-ex]'));
  b.forEach(function(x){x.addEventListener('click',function(){
    var f=x.getAttribute('data-f');
    b.forEach(function(y){y.setAttribute('aria-pressed',y===x?'true':'false');});
    r.forEach(function(e){e.hidden=f!=='all'&&e.getAttribute('data-regions').split(' ').indexOf(f)<0;});
  });});
})();
"""

ROOT_JS = """
(function(){
  var map={en:'en',fr:'fr',id:'id','in':'id',vi:'vi',sw:'sw'};
  var l=navigator.languages||[navigator.language||'en'];
  for(var i=0;i<l.length;i++){var c=String(l[i]).slice(0,2).toLowerCase();if(map[c]){location.replace(map[c]+'/');break;}}
})();
"""

LOGO = (
    '<svg class="logo" width="28" height="28" viewBox="0 0 32 32" aria-hidden="true">'
    '<circle cx="16" cy="16" r="12" fill="none" stroke="#35e0c0" stroke-width="3"/>'
    '<circle cx="16" cy="16" r="4.5" fill="#ffc23d"/></svg>'
)
FAVICON = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">'
    '<rect width="32" height="32" rx="8" fill="#070b1a"/>'
    '<circle cx="16" cy="16" r="9" fill="none" stroke="#35e0c0" stroke-width="3"/>'
    '<circle cx="16" cy="16" r="3.5" fill="#ffc23d"/></svg>\n'
)


def _coin(x: int, y: int, size: int, color: str, glyph: str) -> str:
    """Декоративная монета: круг с общим символом (не логотип бренда)."""
    return (
        f'<svg style="left:{x}px;top:{y}px" width="{size}" height="{size}" viewBox="0 0 80 80">'
        f'<circle cx="40" cy="40" r="36" fill="{color}" fill-opacity=".12" stroke="{color}" stroke-width="3"/>'
        f'<circle cx="40" cy="40" r="28" fill="none" stroke="{color}" stroke-opacity=".35" stroke-width="1.5"/>'
        f'<text x="40" y="53" text-anchor="middle" font-size="38" font-weight="800" fill="{color}" '
        f'font-family="system-ui,Segoe UI,Arial,sans-serif">{glyph}</text></svg>'
    )


ROBOT = (
    '<svg style="left:46px;top:34px" width="128" height="160" viewBox="0 0 160 200">'
    '<line x1="80" y1="26" x2="80" y2="10" stroke="#8c9bff" stroke-width="3"/>'
    '<circle cx="80" cy="8" r="6" fill="#35e0c0"/>'
    '<rect x="28" y="52" width="12" height="26" rx="5" fill="#8c9bff" fill-opacity=".35" stroke="#8c9bff" stroke-width="2"/>'
    '<rect x="120" y="52" width="12" height="26" rx="5" fill="#8c9bff" fill-opacity=".35" stroke="#8c9bff" stroke-width="2"/>'
    '<rect x="40" y="26" width="80" height="76" rx="28" fill="#5b6bd0" fill-opacity=".14" stroke="#5b6bd0" stroke-width="3"/>'
    '<rect x="52" y="46" width="56" height="30" rx="15" fill="#101733" stroke="#35e0c0" stroke-width="2.5"/>'
    '<circle cx="68" cy="61" r="5.5" fill="#35e0c0"/><circle cx="92" cy="61" r="5.5" fill="#35e0c0"/>'
    '<path d="M68 90h24" stroke="#5b6bd0" stroke-width="3" stroke-linecap="round"/>'
    '<rect x="70" y="102" width="20" height="12" fill="#5b6bd0" fill-opacity=".3"/>'
    '<rect x="38" y="114" width="84" height="68" rx="22" fill="#5b6bd0" fill-opacity=".12" stroke="#5b6bd0" stroke-width="3"/>'
    '<circle cx="80" cy="148" r="16" fill="none" stroke="#35e0c0" stroke-width="2.5"/>'
    '<text x="80" y="154" text-anchor="middle" font-size="16" font-weight="800" fill="#35e0c0" '
    'font-family="system-ui,Segoe UI,Arial,sans-serif">AI</text>'
    '<path d="M38 134H18v26M122 134h20v26" fill="none" stroke="#5b6bd0" stroke-width="3" stroke-linecap="round"/>'
    '<circle cx="18" cy="164" r="5" fill="#ffb02e"/><circle cx="142" cy="164" r="5" fill="#ffb02e"/></svg>'
)
AI_CHIP = (
    '<svg style="left:0;top:8px" width="58" height="58" viewBox="0 0 64 64">'
    '<path d="M20 6v8M32 6v8M44 6v8M20 50v8M32 50v8M44 50v8M6 20h8M6 32h8M6 44h8M50 20h8M50 32h8M50 44h8" '
    'stroke="#c58bff" stroke-width="3" stroke-linecap="round"/>'
    '<rect x="14" y="14" width="36" height="36" rx="8" fill="#c58bff" fill-opacity=".14" stroke="#c58bff" stroke-width="3"/>'
    '<text x="32" y="39" text-anchor="middle" font-size="19" font-weight="800" fill="#c58bff" '
    'font-family="system-ui,Segoe UI,Arial,sans-serif">AI</text></svg>'
)
SPARK = (
    '<svg style="left:184px;top:104px" width="30" height="30" viewBox="0 0 30 30">'
    '<path d="M15 2l3.2 9.8L28 15l-9.8 3.2L15 28l-3.2-9.8L2 15l9.8-3.2z" fill="#35e0c0" fill-opacity=".85"/></svg>'
)

COINS = (
    '<div class="coins" aria-hidden="true">'
    + AI_CHIP
    + _coin(166, 0, 64, "#f7931a", "&#8383;")
    + _coin(8, 128, 56, "#627eea", "&#926;")
    + _coin(172, 150, 60, "#26a17b", "&#8366;")
    + "</div>"
)
TICKER = (
    ("AI", "guides/ai-tools-crypto-research/", False, "#7c4dff", "AI"),
    ("BTC", "https://www.coingecko.com/en/coins/bitcoin", True, "#f7931a", "&#8383;"),
    ("ETH", "https://www.coingecko.com/en/coins/ethereum", True, "#627eea", "&#926;"),
    ("USDT", "https://www.coingecko.com/en/coins/tether", True, "#26a17b", "&#8366;"),
    ("SOL", "https://www.coingecko.com/en/coins/solana", True, "#9945ff", "&#9678;"),
    ("USDC", "https://www.coingecko.com/en/coins/usd-coin", True, "#2775ca", "$"),
    ("TON", "https://www.coingecko.com/en/coins/toncoin", True, "#0098ea", "&#9670;"),
)
TICKER_HTML = (
    '<ul class="ticker">'
    + "".join(
        f'<li><a href="{href}"'
        + (' target="_blank" rel="noopener"' if external else "")
        + f'><b style="background:{color}">{glyph}</b>{t}</a></li>'
        for t, href, external, color, glyph in TICKER
    )
    + "</ul>"
)

esc = html.escape

HOME_IMGS = ("robot-4", "robot-1", "robot-5", "robot-2", "robot-6", "robot-3", "robot-8", "robot-7", "robot-9")
GUIDE_IMGS = ("robot-4", "robot-5", "robot-2")
PRE_IMGS = ("robot-1", "robot-2", "robot-3")
# маленькие исходники: показываем мельче и целиком, не растягивая
CONTAIN = {"robot-4", "robot-5", "robot-6", "robot-7", "robot-8", "robot-9"}
BIG_COINS = (
    ("#f7931a", "&#8383;"), ("#627eea", "&#926;"), ("#26a17b", "&#8366;"),
    ("#9945ff", "&#9678;"), ("#2775ca", "$"), ("#0098ea", "&#9670;"),
)


def checker(prefix: str, names: tuple, coins: bool = False) -> str:
    """Фон-шахматка: каждая картинка один раз, зигзагом слева/справа. coins=True: ещё крупные монеты напротив."""
    cells = []
    for r, n in enumerate(names, 1):
        col = 1 if r % 2 else 2
        cls = ' class=c' if n in CONTAIN else ""
        cells.append(f'<i{cls} style="grid-row:{r};--col:{col};--js:{"start" if col == 1 else "end"};background-image:url({prefix}assets/{n}.webp)"></i>')
        if coins:
            for k, al in enumerate(("start", "end")):
                color, glyph = BIG_COINS[((r - 1) * 2 + k) % len(BIG_COINS)]
                cells.append(f'<b class="k" style="grid-row:{r};--col:{3 - col};--js:{"start" if col == 2 else "end"};align-self:{al};background:{color}">{glyph}</b>')
    return f'<div class="checker" style="--rows:{len(names)}" aria-hidden="true">{"".join(cells)}</div>'


def norm(text: str) -> str:
    """Та же нормализация, что и в SEARCH_JS: без регистра и диакритики (đ -> d)."""
    text = unicodedata.normalize("NFD", text.lower().replace("đ", "d"))
    return "".join(c for c in text if not unicodedata.combining(c))


def json_ld(data: dict) -> str:
    return json.dumps(data, ensure_ascii=False).replace("</", "<\\/")


# --------------------------------------------------------------------------- страницы
def tool_row(tool: dict, lang: str, S: dict, L: dict) -> str:
    name = tool["name"]
    desc = tool["desc"].get(lang) or tool["desc"]["en"]
    affiliate = bool(tool.get("affiliate_url"))
    sponsor = bool(tool.get("sponsor"))
    href = tool.get("affiliate_url") or tool["url"]
    rel = "sponsored nofollow noopener" if (affiliate or sponsor) else "noopener"
    tags = ""
    if sponsor:
        tags += f'<span class="tag">{esc(L["sponsored_tag"])}</span>'
    if affiliate:
        tags += f'<span class="tag">{esc(S["partner"])}</span>'
    dots = "".join('<i class="on"></i>' if k < LEVEL_DOTS[tool["level"]] else "<i></i>" for k in range(3))
    checked = ""
    if tool.get("checked"):
        checked = f'<span>{esc(S["checked_on"].format(date=tool["checked"]))}</span>'
    search = norm(f"{name} {desc} {S['q'][tool['category']]}")
    how = ""
    h = HOWTO.get(tool["id"], {}).get("lang", {}).get(lang)
    if h:
        steps = "".join(f"<li>{esc(x)}</li>" for x in h["steps"])
        how = (
            f'<details class="how"><summary>{esc(HOWTO_UI[lang]["summary"])}</summary>'
            f'<ol>{steps}</ol><p class="hnote">{esc(h["note"])}</p></details>'
        )
    return (
        f'<li class="tool" data-tool data-search="{esc(search)}">'
        f'<div><h3>{esc(name)}{tags}</h3><p>{esc(desc)}</p>{how}'
        f'<div class="meta"><span class="lvl"><span class="dots" aria-hidden="true">{dots}</span>'
        f'<span><span class="sr">{esc(L["level"])}: </span>{esc(L["lvl_" + tool["level"]])}</span></span>{checked}</div></div>'
        f'<a class="btn" href="{esc(href)}" target="_blank" rel="{rel}">'
        f'{esc(S["open"].format(tool=name))}<span class="sr">{esc(S["new_tab"])}</span></a></li>'
    )


def exchange_row(ex: dict, lang: str) -> str:
    U, T = EX_UI[lang], EX_TAGS[lang]
    href = ex.get("affiliate_url") or ex["url"]
    rel = "sponsored nofollow noopener" if ex.get("affiliate_url") else "noopener"
    partner = f'<span class="tag">{esc(U["partner"])}</span>' if ex.get("affiliate_url") else ""
    chips = "".join(f"<li>{esc(T[t])}</li>" for t in ex["tags"])
    cc = "".join(f"<li>{esc(c)}</li>" for c in ex["countries"])
    regions = " ".join(ex["regions"])
    return (
        f'<li class="tool" data-ex data-regions="{regions}"><div><h3>{esc(ex["name"])}{partner}</h3>'
        f'<ul class="cc" aria-label="{esc(U["countries"])}">{cc}</ul>'
        f'<ul class="chips">{chips}</ul></div>'
        f'<a class="btn" href="{esc(href)}" target="_blank" rel="{rel}">'
        f'{esc(U["open"].format(name=ex["name"]))}<span class="sr">{esc(SITE[lang]["new_tab"])}</span></a></li>'
    )


def exchanges_section(lang: str) -> str:
    U = EX_UI[lang]
    rows = "".join(exchange_row(e, lang) for e in EXCHANGES)
    btns = "".join(
        f'<button type="button" data-f="{k}" aria-pressed="{"true" if k == "all" else "false"}">{esc(U[k])}</button>'
        for k in ("all", "africa", "sea", "india", "turkey")
    )
    return (
        f'<section id="exchanges" aria-labelledby="h-ex"><h2 id="h-ex">{esc(U["title"])}</h2>'
        f'<p class="exfine">{esc(U["intro"])}</p><div class="fx">{btns}</div>'
        f'<ul class="panel" id="exlist">{rows}</ul></section>'
    )


PAGE_IMGS = {
    "home": ("robot-1", "robot-4", "robot-5"),
    "safety": ("robot-2", "robot-6"),
    "check": ("robot-7", "robot-8"),
    "tools": ("robot-3", "robot-7", "robot-8", "robot-9"),
    "exchanges": ("robot-5", "robot-8"),
    "earn": ("robot-6", "robot-3"),
    "guides": ("robot-4", "robot-7", "robot-2"),
}
GUIDE_SECTION = {slug: ("exchanges" if sec == "money" else sec) for sec, slugs in SECTION_GUIDES.items() for slug in slugs}


def menu(lang: str, up: str, current: str) -> str:
    X = SEC[lang]
    items = [("home", X["nav_home"], f"{up}{lang}/")] + [(k, X[k][0], f"{up}{lang}/{k}/") for k in SECTIONS]
    links = "".join(
        f'<a href="{href}"' + (' aria-current="page"' if key == current else "") + f">{esc(label)}</a>"
        for key, label, href in items
    )
    return f'<nav class="menu" aria-label="menu">{links}</nav>'


def guide_list(slugs, lang: str, up: str) -> str:
    items = "".join(
        f'<li class="tool"><div><h3><a href="{up}{lang}/guides/{slug}/">{esc(GUIDES[slug]["lang"][lang]["title"])}</a></h3>'
        f'<p>{esc(GUIDES[slug]["lang"][lang]["description"])}</p></div></li>'
        for slug in slugs
    )
    return f'<ul class="panel">{items}</ul>'


def render_page(lang: str, tools: list[dict], cfg: dict, year: int, page: str = "home") -> str:
    S, L, G, X = SITE[lang], STRINGS[lang], GUIDE_UI[lang], SEC[lang]
    name, base = cfg["site_name"], cfg["base_url"]
    up = "../" if page == "home" else "../../"
    suffix = "" if page == "home" else f"{page}/"
    url = f"{base}/{lang}/{suffix}"
    if page == "home":
        title, desc, h1, lede = S["title"].format(name=name), S["description"], S["h1"], S["lede"]
    else:
        sec = X[page]
        title, desc, h1, lede = f"{sec[2]} | {name}", sec[1], sec[2], sec[3]

    alternates = "".join(
        f'<link rel="alternate" hreflang="{code}" href="{base}/{code}/{suffix}">' for code in HREFLANG_LANGS
    ) + f'<link rel="alternate" hreflang="x-default" href="{base}/{"" if page == "home" else "en/" + suffix}">'

    if page == "tools":
        ld_obj = {
            "@context": "https://schema.org",
            "@type": "ItemList",
            "name": title,
            "inLanguage": lang,
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": i,
                    "item": {
                        "@type": "SoftwareApplication",
                        "name": t["name"],
                        "description": t["desc"].get(lang) or t["desc"]["en"],
                        "url": t["url"],
                        "applicationCategory": "FinanceApplication",
                    },
                }
                for i, t in enumerate(tools, 1)
            ],
        }
    else:
        ld_obj = {"@context": "https://schema.org", "@type": "WebPage", "name": title, "inLanguage": lang, "url": url}
    ld = json_ld(ld_obj)

    langs_nav = "".join(
        f'<a href="{up}{code}/{suffix}" {lang_attrs(code)}'
        + (' aria-current="page"' if code == lang else "")
        + f">{esc(label)}</a>"
        for code, label in LANGS.items()
    )

    G_title = G["guides_title"]
    checklist_href = f"{up}{lang}/guides/token-check-checklist/"
    cta_start = f'<a class="cta-check" href="{checklist_href}">{esc(GUIDES["token-check-checklist"]["short"][lang])} &rarr;</a>'
    body = ""
    scripts = ""

    if page == "home":
        cards = []
        for key in SECTIONS:
            if key == "check":
                count = X["check_count"]
            elif key == "tools":
                count = X["n_tools"].format(n=len(tools))
            elif key == "guides":
                count = X["n_guides"].format(n=len(GUIDES))
            else:
                slugs = SECTION_GUIDES["earn"] if key == "earn" else (SECTION_GUIDES["safety"] if key == "safety" else SECTION_GUIDES["money"])
                count = X["n_guides"].format(n=len(slugs))
            cards.append(
                f'<li><a class="hub-card" href="{up}{lang}/{key}/"><h2>{esc(X[key][0])}</h2>'
                f'<p>{esc(X[key][1])}</p><span>{esc(count)}</span></a></li>'
            )
        body = (
            f'{TICKER_HTML}<p class="hubstart">{cta_start}</p>'
            f'<h2 class="hubtitle">{esc(X["explore"])}</h2><ul class="hub">{"".join(cards)}</ul>'
        )
    elif page == "safety":
        tips = "".join(f"<li>{esc(tip)}</li>" for tip in S["tips"])
        body = (
            f'<p>{cta_start} <a class="cta-check alt" href="{up}{lang}/check/">{esc(X["check"][0])} &rarr;</a></p>'
            f'<section class="safe" id="safe"><h2>{esc(S["safety_title"])}</h2><ul>{tips}</ul></section>'
            f'<section><h2>{esc(G_title)}</h2>{guide_list(SECTION_GUIDES["safety"], lang, up)}</section>'
        )
    elif page == "check":
        C = CHECK_UI[lang]
        how = "".join(f"<li>{esc(x)}</li>" for x in C["how"])
        body = (
            f'<form id="ck-form" class="ck-form" novalidate>'
            f'<label for="ck-net">{esc(C["label_net"])}</label><select id="ck-net"></select>'
            f'<label for="ck-addr">{esc(C["label_addr"])}</label>'
            f'<input id="ck-addr" type="text" inputmode="text" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="{esc(C["ph_addr"])}">'
            f'<button id="ck-btn" class="btn" type="submit">{esc(C["btn"])}</button></form>'
            f'<p class="ck-note">{esc(C["scope"])}</p><p class="ck-note">{esc(C["privacy"])}</p>'
            f'<p id="ck-err" class="ck-err" role="status" aria-live="polite" hidden></p>'
            f'<div id="ck-out" aria-live="polite" hidden></div>'
            f'<section class="safe"><h2>{esc(C["how_title"])}</h2><ul>{how}</ul></section>'
            f'<p><a class="cta-check" href="{checklist_href}">{esc(C["full_cta"])} &rarr;</a></p>'
        )
        scripts = "<script>" + CHECK_JS.replace("__T__", json.dumps(C, ensure_ascii=False).replace("</", "<\\/")) + "</script>"
    elif page == "tools":
        groups = [(c, [x for x in tools if x["category"] == c]) for c in ORDER]
        groups = [(c, items) for c, items in groups if items]
        asks = []
        for cat, items in groups:
            count = S["tools_one"] if len(items) == 1 else S["tools_many"].format(n=len(items))
            start = f'<span class="start">{esc(S["start_here"])}</span>' if cat == "safety" else ""
            asks.append(
                f'<li><a class="ask{" first" if cat == "safety" else ""}" href="#q-{cat}">'
                f'<span>{esc(S["q"][cat])}{start}</span><small>{esc(count)}</small></a></li>'
            )
        sections = []
        for cat, items in groups:
            rows = "".join(tool_row(t, lang, S, L) for t in items)
            cta = cta_start if cat == "safety" else ""
            sections.append(
                f'<section id="q-{cat}" data-group aria-labelledby="h-{cat}">'
                f'<h2 id="h-{cat}">{esc(S["q"][cat])}</h2>{cta}<ul class="panel">{rows}</ul></section>'
            )
        body = (
            f'<div><label class="sr" for="q">{esc(S["search_label"])}</label>'
            f'<input id="q" type="search" placeholder="{esc(S["search_ph"])}" autocomplete="off"></div>'
            f'<ul class="asks" id="asks">{"".join(asks)}</ul>'
            f'<p class="empty" id="empty" role="status" hidden>{esc(S["no_results"])}</p>'
            f'{"".join(sections)}'
            f'<section><h2>{esc(G_title)}</h2>{guide_list(SECTION_GUIDES["tools"], lang, up)}</section>'
        )
        scripts = f"<script>{SEARCH_JS}</script>"
    elif page == "exchanges":
        body = (
            f'{exchanges_section(lang)}'
            f'<section><h2>{esc(G_title)}</h2>{guide_list(SECTION_GUIDES["money"], lang, up)}</section>'
        )
        scripts = f"<script>{EX_JS}</script>"
    elif page == "earn":
        nots = "".join(f"<li>{esc(x)}</li>" for x in X["earn_not"])
        earn_cta = f'<a class="cta-check" href="{up}{lang}/guides/before-you-join-checklist/">{esc(GUIDES["before-you-join-checklist"]["short"][lang])} &rarr;</a>'
        body = (
            f'<section class="safe"><h2>{esc(X["earn_not_title"])}</h2><ul>{nots}</ul>'
            f'<p class="more">{esc(X["earn_warn"])}</p></section>'
            f'<p>{earn_cta}</p>'
            f'<section><h2>{esc(G_title)}</h2>{guide_list(SECTION_GUIDES["earn"], lang, up)}</section>'
        )
    else:  # guides
        blocks = []
        for key, slugs in (("safety", SECTION_GUIDES["safety"]), ("tools", SECTION_GUIDES["tools"]), ("exchanges", SECTION_GUIDES["money"]), ("earn", SECTION_GUIDES["earn"])):
            blocks.append(f'<section><h2>{esc(X[key][0])}</h2>{guide_list(slugs, lang, up)}</section>')
        body = "".join(blocks)

    join = ""
    if page == "home":
        actions = ""
        if cfg.get("bot_username"):
            actions += f'<a class="btn" href="https://t.me/{esc(cfg["bot_username"])}" rel="noopener">{esc(S["tg_button"])}</a>'
        if cfg.get("newsletter_action"):
            actions += (
                f'<form class="mail" action="{esc(cfg["newsletter_action"])}" method="post">'
                f'<label for="email">{esc(S["email_label"])}</label>'
                f'<input id="email" name="email" type="email" autocomplete="email" required>'
                f'<button class="btn" type="submit">{esc(S["email_button"])}</button></form>'
            )
        if actions:
            join = (
                f'<section class="join" id="join"><h2>{esc(S["join_title"])}</h2>'
                f'<p>{esc(S["join_text"])}</p>{actions}</section>'
            )

    coins = COINS if page == "home" else ""
    return f"""<!doctype html>
<html lang="{HTML_LANG.get(lang, lang)}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
{alternates}
<meta property="og:type" content="website">
<meta property="og:site_name" content="{esc(name)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="{OG_LOCALE[lang]}">
<meta name="twitter:card" content="summary">
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="{up}favicon.svg" type="image/svg+xml">
<style>{CSS}</style>
<script type="application/ld+json">{ld}</script>
</head>
<body class="bg">
{checker(up, PAGE_IMGS[page], True)}
<a class="skip" href="#main">{esc(S["skip"])}</a>
<div class="wrap">
<header class="top">
<a class="brand" href="{up}{lang}/">{LOGO}<span>{esc(name)}</span></a>
<nav class="langs" aria-label="{esc(S["lang_label"])}">{langs_nav}</nav>
</header>
{menu(lang, up, page)}
<main id="main">
{coins}
<h1>{esc(h1)}</h1>
<p class="lede">{esc(lede)}</p>
{body}
{join}
</main>
<footer class="fine">
<h2>{esc(S["disclosure_title"])}</h2>
<p>{esc(S["disclosure"])}</p>
<p>&copy; {year} {esc(name)}</p>
</footer>
</div>
{scripts}
</body>
</html>
"""


def rich(text: str) -> str:
    """Экранирует текст и превращает **выделение** в <strong>."""
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", esc(text))


def render_blocks(blocks: list) -> str:
    out = []
    for kind, value in blocks:
        if kind == "h":
            out.append(f"<h2>{esc(value)}</h2>")
        elif kind == "p":
            out.append(f"<p>{rich(value)}</p>")
        elif kind == "check":
            items = "".join(f'<li><label><input type="checkbox"><span>{rich(item)}</span></label></li>' for item in value)
            out.append(f'<ul class="checklist">{items}</ul>')
        elif kind in ("ul", "ol"):
            items = "".join(f"<li>{rich(item)}</li>" for item in value)
            out.append(f"<{kind}>{items}</{kind}>")
        else:
            raise ValueError(f"неизвестный тип блока: {kind}")
    return "\n".join(out)


def render_guide(lang: str, slug: str, by_id: dict, cfg: dict) -> str:
    S, L, G = SITE[lang], STRINGS[lang], GUIDE_UI[lang]
    guide = GUIDES[slug]
    g = guide["lang"][lang]
    name, base = cfg["site_name"], cfg["base_url"]
    title = f"{g['title']} | {name}"
    url = f"{base}/{lang}/guides/{slug}/"

    alternates = "".join(
        f'<link rel="alternate" hreflang="{code}" href="{base}/{code}/guides/{slug}/">' for code in HREFLANG_LANGS
    ) + f'<link rel="alternate" hreflang="x-default" href="{base}/en/guides/{slug}/">'

    ld = json_ld(
        {
            "@context": "https://schema.org",
            "@type": "Article",
            "headline": g["title"],
            "description": g["description"],
            "inLanguage": lang,
            "mainEntityOfPage": url,
            "author": {"@type": "Organization", "name": name},
            "publisher": {"@type": "Organization", "name": name},
        }
    )

    langs_nav = "".join(
        f'<a href="../../../{code}/guides/{slug}/" {lang_attrs(code)}'
        + (' aria-current="page"' if code == lang else "")
        + f">{esc(label)}</a>"
        for code, label in LANGS.items()
    )

    rows = "".join(tool_row(by_id[i], lang, S, L) for i in guide["tools"] if i in by_id)
    tools_box = (
        f'<section class="tools-box" aria-labelledby="h-tools"><h2 id="h-tools">{esc(G["tools_title"])}</h2>'
        f'<ul class="panel">{rows}</ul></section>'
        if rows
        else ""
    )

    return f"""<!doctype html>
<html lang="{HTML_LANG.get(lang, lang)}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(g["description"])}">
<link rel="canonical" href="{url}">
{alternates}
<meta property="og:type" content="article">
<meta property="og:site_name" content="{esc(name)}">
<meta property="og:title" content="{esc(g["title"])}">
<meta property="og:description" content="{esc(g["description"])}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="{OG_LOCALE[lang]}">
<meta name="twitter:card" content="summary">
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="../../../favicon.svg" type="image/svg+xml">
<style>{CSS}</style>
<script type="application/ld+json">{ld}</script>
</head>
<body class="bg">
{checker("../../../", GUIDE_IMGS)}
<a class="skip" href="#main">{esc(S["skip"])}</a>
<div class="wrap">
<header class="top">
<a class="brand" href="../../">{LOGO}<span>{esc(name)}</span></a>
<nav class="langs" aria-label="{esc(S["lang_label"])}">{langs_nav}</nav>
</header>
{menu(lang, "../../../", "guides")}
<main id="main" class="g">
<a class="back" href="../../{GUIDE_SECTION.get(slug, "guides")}/">&larr; {esc(SEC[lang][GUIDE_SECTION.get(slug, "guides")][0])}</a>
<h1>{esc(g["title"])}</h1>
<article class="prose">
<p class="lead">{esc(g["intro"])}</p>
{render_blocks(g["blocks"])}
</article>
{tools_box}
</main>
<footer class="fine">
<h2>{esc(S["disclosure_title"])}</h2>
<p>{esc(G["disclaimer"])} {esc(S["disclosure"])}</p>
<p>&copy; {dt.datetime.now(dt.timezone.utc).year} {esc(name)}</p>
</footer>
</div>
</body>
</html>
"""


PASS_JS = """
(function(){
  var q=location.search;if(!q)return;
  [].slice.call(document.querySelectorAll('a[data-pass]')).forEach(function(a){
    var h=a.getAttribute('href');if(h.indexOf('?')<0)a.setAttribute('href',h.replace(/(#.*)?$/,q+'$1'));
  });
})();
"""


def render_prelanding(lang: str, cfg: dict) -> str:
    P, name, base = PRE[lang], cfg["site_name"], cfg["base_url"]
    paras = "".join(f"<p>{esc(x)}</p>" for x in P["paras"])
    cards = "".join(f'<li class="tool"><div><h3>{esc(t)}</h3><p>{esc(d)}</p></div></li>' for t, d in P["cards"])
    ctas = f'<a class="btn" href="../../{lang}/guides/" data-pass>{esc(P["cta_site"])}</a>'
    if cfg.get("tg_channel"):
        ctas += f'<a class="btn alt" href="{esc(cfg["tg_channel"])}" target="_blank" rel="noopener">{esc(P["cta_tg"])}</a>'
    if cfg.get("bot_username"):
        ctas += f'<a class="btn alt" href="https://t.me/{esc(cfg["bot_username"])}" target="_blank" rel="noopener">{esc(P["cta_bot"])}</a>'
    return f"""<!doctype html>
<html lang="{HTML_LANG.get(lang, lang)}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(P["title"])}</title>
<meta name="description" content="{esc(P["description"])}">
<meta name="robots" content="noindex,follow">
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="../../favicon.svg" type="image/svg+xml">
<style>{CSS}</style>
</head>
<body class="pre">
{checker("../../", PRE_IMGS)}
<div class="wrap">
<header class="top"><span class="brand">{LOGO}<span>{esc(name)}</span></span></header>
<main>
<h1>{esc(P["h1"])}</h1>
<div class="prose pre-text">{paras}</div>
<div class="prose pre-text"><h2>{esc(P["soon_title"])}</h2><p>{esc(P["soon"])}</p></div>
<div class="prose pre-text"><h2>{esc(P["mission_title"])}</h2><p>{esc(P["mission"])}</p></div>
<div class="cta-row">{ctas}</div>
<section class="safe" aria-labelledby="h-honest"><h2 id="h-honest">{esc(P["honest_title"])}</h2><p>{esc(P["honest"])}</p></section>
<section aria-labelledby="h-cards"><h2 id="h-cards">{esc(P["cards_title"])}</h2><ul class="panel">{cards}</ul></section>
<div class="cta-row">{ctas}</div>
</main>
<footer class="fine"><p>{esc(P["disclaimer"])}</p><p>&copy; {dt.datetime.now(dt.timezone.utc).year} {esc(name)}</p></footer>
</div>
<script>{PASS_JS}</script>
</body>
</html>
"""


def render_prelanding_root(cfg: dict) -> str:
    links = "".join(
        f'<li><a class="ask" href="../{code}/start/"{lang_attrs(code)}>{esc(label)}</a></li>' for code, label in LANGS.items()
    )
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(cfg["site_name"])}</title>
<meta name="robots" content="noindex,follow">
<link rel="icon" href="../favicon.svg" type="image/svg+xml">
<style>{CSS}</style>
</head>
<body>
<div class="wrap"><header class="top"><span class="brand">{LOGO}<span>{esc(cfg["site_name"])}</span></span></header>
<main><h1>{esc(cfg["site_name"])}</h1><ul class="asks">{links}</ul></main></div>
<script>
(function(){{var map={{en:'en',fr:'fr',id:'id','in':'id',vi:'vi',sw:'sw'}};var l=navigator.languages||[navigator.language||'en'];
for(var i=0;i<l.length;i++){{var c=String(l[i]).slice(0,2).toLowerCase();if(map[c]){{location.replace('/'+map[c]+'/start/'+location.search);break;}}}}}})();
</script>
</body>
</html>
"""


def render_root(cfg: dict) -> str:
    name, base = cfg["site_name"], cfg["base_url"]
    alternates = "".join(
        f'<link rel="alternate" hreflang="{code}" href="{base}/{code}/">' for code in HREFLANG_LANGS
    ) + f'<link rel="alternate" hreflang="x-default" href="{base}/">'
    links = "".join(
        f'<li><a class="ask" href="{code}/"{lang_attrs(code)}>{esc(label)}</a></li>'
        for code, label in LANGS.items()
    )
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(name)}</title>
<meta name="description" content="{esc(SITE["en"]["description"])}">
<link rel="canonical" href="{base}/">
{alternates}
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<style>{CSS}</style>
</head>
<body>
<div class="wrap">
<header class="top"><span class="brand">{LOGO}<span>{esc(name)}</span></span></header>
<main>
<h1>{esc(name)}</h1>
<ul class="asks">{links}</ul>
</main>
</div>
<script>{ROOT_JS}</script>
</body>
</html>
"""


def render_404(cfg: dict) -> str:
    links = "".join(
        f'<li><a class="ask" href="/{code}/"{lang_attrs(code)}>{esc(label)}</a></li>' for code, label in LANGS.items()
    )
    blocks = "".join(
        f'<p lang="{HTML_LANG.get(code, code)}"><strong>{esc(SITE[code]["not_found"])}</strong><br>{esc(SITE[code]["not_found_text"])}</p>'
        for code in LANGS
    )
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex">
<title>404 {esc(cfg["site_name"])}</title>
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<style>{CSS}</style>
</head>
<body>
<div class="wrap"><main>
<h1>404</h1>
{blocks}
<ul class="asks">{links}</ul>
</main></div>
</body>
</html>
"""


def render_sitemap(cfg: dict, today: str) -> str:
    base = cfg["base_url"]
    entries = [f"<url><loc>{base}/</loc><lastmod>{today}</lastmod></url>"]
    for lang in LANGS:
        alts = "".join(
            f'<xhtml:link rel="alternate" hreflang="{c}" href="{base}/{c}/"/>' for c in HREFLANG_LANGS
        ) + f'<xhtml:link rel="alternate" hreflang="x-default" href="{base}/"/>'
        entries.append(f"<url><loc>{base}/{lang}/</loc><lastmod>{today}</lastmod>{alts}</url>")
    for key in SECTIONS:
        alts = "".join(
            f'<xhtml:link rel="alternate" hreflang="{c}" href="{base}/{c}/{key}/"/>' for c in HREFLANG_LANGS
        ) + f'<xhtml:link rel="alternate" hreflang="x-default" href="{base}/en/{key}/"/>'
        for lang in LANGS:
            entries.append(f"<url><loc>{base}/{lang}/{key}/</loc><lastmod>{today}</lastmod>{alts}</url>")
    for slug in GUIDES:
        alts = "".join(
            f'<xhtml:link rel="alternate" hreflang="{c}" href="{base}/{c}/guides/{slug}/"/>' for c in HREFLANG_LANGS
        ) + f'<xhtml:link rel="alternate" hreflang="x-default" href="{base}/en/guides/{slug}/"/>'
        for lang in LANGS:
            entries.append(
                f"<url><loc>{base}/{lang}/guides/{slug}/</loc><lastmod>{today}</lastmod>{alts}</url>"
            )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "\n".join(entries)
        + "\n</urlset>\n"
    )


# --------------------------------------------------------------------------- сборка
def load_config(args: argparse.Namespace) -> dict:
    cfg = {
        "site_name": "ChainScout",
        "base_url": DEFAULT_BASE,
        "bot_username": "",
        "newsletter_action": "",
        "tg_channel": "",
        "approved_sponsors": [],
    }
    path = HERE / "site.config.json"
    if path.exists():
        cfg.update(json.loads(path.read_text("utf-8")))
    if args.base_url:
        cfg["base_url"] = args.base_url
    if args.bot_username is not None:
        cfg["bot_username"] = args.bot_username
    if args.newsletter_action is not None:
        cfg["newsletter_action"] = args.newsletter_action
    cfg["base_url"] = cfg["base_url"].rstrip("/")
    if not cfg["base_url"].startswith("https://"):
        sys.exit("base_url должен начинаться с https://")
    if cfg["bot_username"] and not re.fullmatch(r"[A-Za-z0-9_]{5,32}", cfg["bot_username"]):
        sys.exit("bot_username: только латиница, цифры и _, 5-32 символа, без @")
    if cfg["tg_channel"] and not cfg["tg_channel"].startswith("https://t.me/"):
        sys.exit("tg_channel должен начинаться с https://t.me/")
    if cfg["newsletter_action"] and not cfg["newsletter_action"].startswith("https://"):
        sys.exit("newsletter_action должен начинаться с https://")
    return cfg


def load_tools(cfg: dict) -> list[dict]:
    for path in (HERE / "catalog.json", HERE.parent / "catalog.json"):
        if path.exists():
            catalog = json.loads(path.read_text("utf-8"))
            extend(catalog)
            break
    else:
        sys.exit("catalog.json не найден рядом со скриптом")
    approved = set(cfg["approved_sponsors"])
    # Как в боте: спонсорские записи не показываются, пока владелец их не одобрил.
    return [x for x in catalog if not x.get("sponsor") or x["id"] in approved]


def main() -> None:
    parser = argparse.ArgumentParser(description="Сборка сайта ChainScout")
    parser.add_argument("--out", default=str(HERE / "dist"))
    parser.add_argument("--base-url")
    parser.add_argument("--bot-username")
    parser.add_argument("--newsletter-action")
    args = parser.parse_args()

    cfg = load_config(args)
    tools = load_tools(cfg)
    today = dt.datetime.now(dt.timezone.utc)
    out = Path(args.out)
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)

    for lang in LANGS:
        (out / lang).mkdir()
        (out / lang / "index.html").write_text(render_page(lang, tools, cfg, today.year), "utf-8")
        for key in SECTIONS:
            (out / lang / key).mkdir()
            (out / lang / key / "index.html").write_text(render_page(lang, tools, cfg, today.year, key), "utf-8")
    by_id = {t["id"]: t for t in tools}
    for slug in GUIDES:
        for lang in LANGS:
            gdir = out / lang / "guides" / slug
            gdir.mkdir(parents=True)
            (gdir / "index.html").write_text(render_guide(lang, slug, by_id, cfg), "utf-8")
    for lang in LANGS:
        pdir = out / lang / "start"
        pdir.mkdir(parents=True)
        (pdir / "index.html").write_text(render_prelanding(lang, cfg), "utf-8")
    (out / "start").mkdir()
    (out / "start" / "index.html").write_text(render_prelanding_root(cfg), "utf-8")
    (out / "index.html").write_text(render_root(cfg), "utf-8")
    (out / "404.html").write_text(render_404(cfg), "utf-8")
    if (HERE / "assets").exists():
        shutil.copytree(HERE / "assets", out / "assets")
    (out / "favicon.svg").write_text(FAVICON, "utf-8")
    (out / "sitemap.xml").write_text(render_sitemap(cfg, today.strftime("%Y-%m-%d")), "utf-8")
    (out / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {cfg['base_url']}/sitemap.xml\n", "utf-8")

    print(f"Готово: {len(tools)} инструментов, {len(GUIDES)} гидов, {len(LANGS)} языков -> {out}")
    if cfg["base_url"] == DEFAULT_BASE:
        print("Внимание: base_url всё ещё https://example.com. Впишите свой домен в site.config.json до публикации.")
    if not cfg["bot_username"] and not cfg["newsletter_action"]:
        print("Подсказка: раздел подписки скрыт. Укажите bot_username или newsletter_action в site.config.json.")


if __name__ == "__main__":
    main()
