"""Makes site.json, what SASY knows, from frontend/data and the pages. Run it after changing either: python3 -B cloudflare/make-site.py"""
import importlib.util, json, pathlib, sys, types

ROOT = pathlib.Path(__file__).resolve().parent.parent


class Stub(types.ModuleType):
    """index.py was the old server; only its text functions are used here, so its libraries need not be installed."""
    def __getattr__(self, name):
        if name.startswith("__"):
            raise AttributeError(name)
        return type(name, (), {"__init__": lambda s, *a, **k: None, "__getattr__": lambda s, n: (lambda *a, **k: (lambda f: f))})


for _ in range(20):
    try:
        spec = importlib.util.spec_from_file_location("old_server", ROOT / "frontend/api/index.py")
        old = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(old)
        break
    except ModuleNotFoundError as e:
        sys.modules[e.name] = Stub(e.name)

data = lambda name: json.loads((ROOT / "frontend/data" / name).read_text(encoding="utf-8"))
site = {"system": old.SASY_SYSTEM, "digest": old.profile_digest(), "corpus": [{"text": d["text"], "meta": d["meta"]} for d in old.build_corpus()],
        "profile": data("profile.json"), "projects": data("projects.json"), "skills": data("skills.json")}
(ROOT / "cloudflare/site.json").write_text(json.dumps(site, ensure_ascii=False), encoding="utf-8")
print(len(site["corpus"]), "notes")
