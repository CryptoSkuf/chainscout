"""python3 i18n/build_part.py <N>: читает i18n/parts/p1_N.py (списки HI и TR в порядке ключей todo/p1_N.json), пишет done/hi_p1_N.json и done/tr_p1_N.json и проверяет."""
import importlib.util, json, subprocess, sys
n = sys.argv[1]
keys = list(json.load(open(f"todo/p1_{n}.json", encoding="utf-8")))
spec = importlib.util.spec_from_file_location("part", f"parts/p1_{n}.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
for lang, vals in (("hi", m.HI), ("tr", m.TR)):
    assert len(vals) == len(keys), (lang, len(vals), len(keys))
    json.dump(dict(zip(keys, vals)), open(f"done/{lang}_p1_{n}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    json.dump({k: "" for k in keys}, open(f"todo/{lang}_p1_{n}.json", "w", encoding="utf-8"), ensure_ascii=False)
    subprocess.run([sys.executable, "check_tm.py", f"todo/{lang}_p1_{n}.json", f"done/{lang}_p1_{n}.json", lang])
