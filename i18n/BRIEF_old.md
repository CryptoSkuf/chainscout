# Brief: translate new strings into fr, id, vi, sw, simple
Project: ChainScout (free educational crypto-safety site and Telegram bot), already in 6 languages (English, French, Indonesian, Vietnamese, Swahili, "Simple English"). New content was added in English only (exchange tags, two country guides for India and Türkiye, two tool how-tos, tool descriptions). Translate ONLY these 73 new strings per language.

FILES (JSON: same English keys, empty values):
- /home/claude/proj/i18n/todo/fr.json -> write /home/claude/proj/i18n/done/fr.json (French, formal "vous")
- .../id.json -> done/id.json (Indonesian, polite "Anda")
- .../vi.json -> done/vi.json (Vietnamese, plain "bạn")
- .../sw.json -> done/sw.json (Swahili, plain, polite)
- .../simple.json -> done/simple.json ("Simple English": rewrite each string in very simple English: short sentences, common words, no idioms, same meaning and same warnings; not a copy)
Keys must be EXACTLY the English keys (byte for byte).
Validate each: cd /home/claude/proj && python3 i18n/check_tm.py i18n/todo/XX.json i18n/done/XX.json XX  (XX=fr,id,vi,sw,simple) until "ошибок 0".
Write long files in parts into the scratchpad dir /tmp/claude-0/-home-claude/9582fab9-21b9-5c07-b478-e4d7635218ff/scratchpad/ and merge with a tiny python script. Do not edit anything else in the project.
For consistent terminology look at how the project already translates similar content: /home/claude/proj/guides_more_i.py, guides_more_j.py, howto_more_d.py, howto_more_e.py, exchanges.py (TAGS and UI per language).
RULES: keep placeholders {x}, HTML tags, line breaks, **bold**, URLs, emoji, numbers, % and brand names (CoinDCX, ZebPay, Paribu, BtcTurk, KoinX, SPK, FIU-IND, UPI, TDS, Telegram, /scam ...) unchanged. Never turn a warning into a guarantee; keep every disclaimer ("information only", "not tax or legal advice") with the same strength; add no claims. Exchange tags are very short labels: keep them short.
Final reply: one line per language with the validator result.
