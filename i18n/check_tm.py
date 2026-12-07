"""Проверка файла перевода: python3 i18n/check_tm.py <todo.json> <done.json> <код языка>
Ключи должны совпадать, значения не пустые, а плейсхолдеры {x}, теги HTML, ** , ссылки и переносы строк сохранены."""
import json
import re
import sys


def sig(s: str):
    urls = [u.rstrip(".,;:") for u in re.findall(r"https?://[^\s)<>\"']+", s)]
    return (sorted(re.findall(r"\{[^}]*\}", s)), sorted(re.findall(r"</?[a-zA-Z]+[^>]*>", s)), s.count("**"), sorted(urls), s.count("\n"))


def main(todo_path, done_path, lang):
    todo = json.load(open(todo_path, encoding="utf-8"))
    done = json.load(open(done_path, encoding="utf-8"))
    errors = []
    if set(todo) != set(done):
        miss = set(todo) - set(done)
        extra = set(done) - set(todo)
        errors.append(f"ключи не совпадают: нет {len(miss)}, лишних {len(extra)}")
        for k in list(miss)[:5]:
            errors.append(f"  нет: {k[:80]!r}")
        for k in list(extra)[:5]:
            errors.append(f"  лишний: {k[:80]!r}")
    for k, v in done.items():
        if k not in todo:
            continue
        if not isinstance(v, str) or not v.strip():
            errors.append(f"пусто: {k[:80]!r}")
            continue
        if sig(k) != sig(v):
            errors.append(f"не совпали плейсхолдеры/теги/ссылки/переносы: {k[:80]!r} -> {v[:80]!r}")
        if lang == "hi" and len(k) > 30 and not re.search(r"[ऀ-ॿ]", v):
            errors.append(f"нет деванагари: {k[:80]!r}")
        if lang in ("tr", "fr", "id", "vi", "sw") and len(k) > 40 and v == k:
            errors.append(f"не переведено: {k[:80]!r}")
    print(f"{done_path}: {len(done)} из {len(todo)}, ошибок {len(errors)}")
    for e in errors[:40]:
        print(e)
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main(*sys.argv[1:4])
