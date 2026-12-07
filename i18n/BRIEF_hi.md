# Brief: translate chunk into HINDI
Project: ChainScout, a free educational site and Telegram bot that teaches beginners to stay safe with crypto (scam checks, guides, tool directory). Audience for this language: beginners in India.

TASK: translate English strings into natural, simple Hindi (Devanagari).
- Input: /home/claude/proj/i18n/todo/hi_N.json (JSON object: each key is an English string, value empty). N is given in your prompt.
- Output: /home/claude/proj/i18n/done/hi_N.json with EXACTLY the same keys (byte for byte) and the Hindi translation as the value.
- Validate: cd /home/claude/proj && python3 i18n/check_tm.py i18n/todo/hi_N.json i18n/done/hi_N.json hi   Repeat until it prints "ошибок 0".
- The output is large: write it in 2-3 parts into the scratchpad dir /tmp/claude-0/-home-claude/9582fab9-21b9-5c07-b478-e4d7635218ff/scratchpad/ (e.g. hi_N_a.json) and merge with a tiny python script into the final file. Do not edit anything else in the project.

RULES (strict):
1. Keep unchanged: placeholders like {name} {n} {count}; HTML tags (<b>, </b>, <i>, <code>); line breaks (same number of newlines); **bold** markers; URLs; emoji; numbers and % signs; code like 0x...; brand/product names (Binance, Etherscan, CoinGecko, GoPlus, Arkham, DeBank, Telegram, ChainScout, UPI, FIU-IND, TDS, EVM, ETH, BTC, USDT, CoinDCX, ZebPay, KoinX ...). Slash commands like /scam stay.
2. Tone: plain, friendly, respectful "आप" form, short sentences, everyday Hindi. Beginners: avoid heavy Sanskritized words. Common tech words in Devanagari transliteration.
3. Never turn warnings into guarantees. Keep every disclaimer ("information only, not financial advice", "this does not mean it is safe", "not legal/tax advice") with the same strength. Add no claims, predictions or advice that are not in the source.
4. Glossary: wallet=वॉलेट; exchange=एक्सचेंज; token=टोकन; coin=कॉइन; scam=स्कैम (धोखाधड़ी); seed phrase=सीड फ्रेज़; private key=प्राइवेट की; airdrop=एयरड्रॉप; stablecoin=स्टेबलकॉइन; on-chain=ऑन-चेन; red flag=चेतावनी का संकेत; guide=गाइड; tool=टूल; bot=बॉट; check=जाँच; risk=जोखिम; liquidity pool=लिक्विडिटी पूल; contract address=कॉन्ट्रैक्ट एड्रेस; network=नेटवर्क; whale=व्हेल; honeypot=हनीपॉट; "Information only, not financial advice."=केवल जानकारी, वित्तीय सलाह नहीं।; Check (button)=जाँचें; Open=खोलें; Back=वापस; Menu=मेन्यू.
5. Very short strings are button labels: keep them short.
6. Each value is a plain string (no extra keys/comments). Valid UTF-8 JSON.
Final reply: one line, number of strings translated and whether the validator printed 0 errors.
