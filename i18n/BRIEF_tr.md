# Brief: translate chunk into TURKISH
Project: ChainScout, a free educational site and Telegram bot that teaches beginners to stay safe with crypto (scam checks, guides, tool directory). Audience for this language: beginners in Türkiye.

TASK: translate English strings into natural, simple Turkish.
- Input: /home/claude/proj/i18n/todo/tr_N.json (JSON object: each key is an English string, value empty). N is given in your prompt.
- Output: /home/claude/proj/i18n/done/tr_N.json with EXACTLY the same keys (byte for byte) and the Turkish translation as the value.
- Validate: cd /home/claude/proj && python3 i18n/check_tm.py i18n/todo/tr_N.json i18n/done/tr_N.json tr   Repeat until it prints "ошибок 0".
- The output is large: write it in 2-3 parts into the scratchpad dir /tmp/claude-0/-home-claude/9582fab9-21b9-5c07-b478-e4d7635218ff/scratchpad/ (e.g. tr_N_a.json) and merge with a tiny python script into the final file. Do not edit anything else in the project.

RULES (strict):
1. Keep unchanged: placeholders like {name} {n} {count}; HTML tags (<b>, </b>, <i>, <code>); line breaks (same number of newlines); **bold** markers; URLs; emoji; numbers and % signs; code like 0x...; brand/product names (Binance, Binance TR, BtcTurk, Paribu, Etherscan, CoinGecko, GoPlus, Arkham, DeBank, Telegram, ChainScout, SPK, FIU-IND, EVM, ETH, BTC, USDT, KoinX ...). Slash commands like /scam stay.
2. Tone: plain, friendly, respectful "siz" form, short sentences, everyday Turkish. Beginners. Correct Turkish characters (ç ğ ı İ ö ş ü).
3. Never turn warnings into guarantees. Keep every disclaimer ("information only, not financial advice", "this does not mean it is safe", "not legal/tax advice") with the same strength. Add no claims, predictions or advice that are not in the source.
4. Glossary: wallet=cüzdan; exchange=borsa; token=token; coin=coin; scam=dolandırıcılık; seed phrase=kurtarma ifadesi (seed phrase); private key=özel anahtar; airdrop=airdrop; stablecoin=stablecoin; on-chain=zincir üstü; red flag=uyarı işareti; guide=rehber; tool=araç; bot=bot; check=kontrol; risk=risk; liquidity pool=likidite havuzu; contract address=sözleşme adresi; network=ağ; whale=balina; honeypot=honeypot; "Information only, not financial advice."=Yalnızca bilgi amaçlıdır, finansal tavsiye değildir.; Check (button)=Kontrol et; Open=Aç; Back=Geri; Menu=Menü; crypto asset=kripto varlık; SPK=SPK (Sermaye Piyasası Kurulu).
5. Very short strings are button labels: keep them short.
6. Each value is a plain string (no extra keys/comments). Valid UTF-8 JSON.
Final reply: one line, number of strings translated and whether the validator printed 0 errors.
