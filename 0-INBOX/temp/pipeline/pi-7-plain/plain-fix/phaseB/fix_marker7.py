"""pi-7 Phase B: the one marker per language inside the editor's remark at ^7-61-45 goes back to where the copy in use has
it (after the clause «… na dissanti,»), not where add_markers.py placed it by proportion. usage: fix_marker7.py hi|mr"""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
lg = sys.argv[1]; f = HERE / f"track-{lg}-3.md"; t = f.read_text(encoding="utf-8")
old, new = {"hi": ("पद नहीं ↩️ दिखते; वेदना", "पद नहीं दिखते; ↩️ वेदना"),
            "mr": ("दिसत नाहीत; वेदनांच्या आणि दिसणाऱ्या व आघात ↩️ करणाऱ्या", "दिसत नाहीत; ↩️ वेदनांच्या आणि दिसणाऱ्या व आघात करणाऱ्या")}[lg]
assert t.count(old) == 1
t2 = t.replace(old, new)
assert t2.replace(" ↩️", "") == t.replace(" ↩️", "") and t2.count("↩️") == t.count("↩️")
f.write_text(t2, encoding="utf-8", newline=""); print(lg, "marker moved at ^7-61-45")
