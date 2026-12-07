"""Добавляет хинди (hi) и турецкий (tr) ко всем языковым словарям проекта.

Правило: везде, где есть словарь с ключами «en» и ещё хотя бы одним из старых языков, к нему добавляются
ключи «hi» и «tr». Значение берётся из «памяти переводов» i18n/tm_hi.json и i18n/tm_tr.json
(английская строка -> перевод). Если перевода нет, остаётся английская строка, а запись попадает в MISSING.
Так английский текст остаётся единственным источником правды, а переводы хранятся отдельно.
"""
import json
from pathlib import Path

NEW = ("hi", "tr")
OLD = ("fr", "id", "vi", "sw", "simple")
ALL = OLD + NEW  # все языки кроме английского
LANG_KEYS = set(ALL) | {"en"}
KINDS = {"h", "p", "ul", "ol", "check"}  # типы блоков гида, не текст
HERE = Path(__file__).resolve().parent / "i18n"

_TM: dict = {}
MISSING: dict = {code: set() for code in ALL}


def _tm(code: str) -> dict:
    if code not in _TM:
        path = HERE / f"tm_{code}.json"
        _TM[code] = json.loads(path.read_text("utf-8")) if path.exists() else {}
    return _TM[code]


def _tr(value, code):
    if isinstance(value, str):
        if value in KINDS or not value.strip():
            return value
        tm = _tm(code)
        if value in tm and tm[value]:
            return tm[value]
        MISSING[code].add(value)
        return value
    if isinstance(value, list):
        return [_tr(v, code) for v in value]
    if isinstance(value, tuple):
        return tuple(_tr(v, code) for v in value)
    if isinstance(value, dict):
        return {k: _tr(v, code) for k, v in value.items()}
    return value


def _is_lang_dict(d) -> bool:
    """Словарь вида {"en": ..., "fr": ...}: все ключи это коды языков, «en» есть (допустим словарь только с «en»)."""
    return isinstance(d, dict) and "en" in d and set(d) <= LANG_KEYS


def extend(obj):
    """Меняет obj на месте и возвращает его."""
    if isinstance(obj, dict):
        for v in list(obj.values()):
            extend(v)
        if _is_lang_dict(obj):
            for code in ALL:
                if code not in obj:
                    obj[code] = _tr(obj["en"], code)
    elif isinstance(obj, (list, tuple)):
        for v in obj:
            extend(v)
    return obj


def collect(obj, out: set):
    """Собирает все английские строки, которые нужно перевести."""
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k == "en" and _is_lang_dict(obj):
                _walk_strings(v, out)
            else:
                collect(v, out)
    elif isinstance(obj, (list, tuple)):
        for v in obj:
            collect(v, out)


def _walk_strings(value, out: set):
    if isinstance(value, str):
        if value not in KINDS and value.strip():
            out.add(value)
    elif isinstance(value, (list, tuple)):
        for v in value:
            _walk_strings(v, out)
    elif isinstance(value, dict):
        for v in value.values():
            _walk_strings(v, out)


def add_en(target: dict, additions: dict):
    """target = {язык: {ключ: текст}}. Добавляет новые ключи из английского словаря во все уже существующие языки
    (переводы берутся из памяти переводов). hi и tr потом создаст extend() целиком из английского."""
    for code in OLD:
        if code in target:
            target[code].update(_tr(additions, code))
    target["en"].update(additions)
