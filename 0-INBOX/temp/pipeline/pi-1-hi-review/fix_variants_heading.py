"""Hindi pi-1 (user 2026-12-02): keep 8 reading variants (पाठभेद); these 6 make no difference in Hindi and become
spelling notes (वर्तनी-भेद): ^1-5, ^1-1007, ^1-1024, ^1-1041, ^1-1158, ^1-1464. And no bracket in a heading:
the spelling note in the heading ^1-1-3-1-0 goes. All three copies. usage: fix_variants_heading.py [--write]"""
import sys, pathlib
REPO = pathlib.Path(__file__).resolve().parents[4]
H = REPO / "AI_translation/hindi"
FILES = [REPO / "3-TRANSFORMATIONS/Translations/hi-Contemporary-Hindi-Abhidhamma/pi-1-hindi-plain.md",
         H / "pi-1-hindi-plain.md"] + sorted((H / "pi-1-hindi-plain-rails_split_chapters").glob("*.md"))
SUB = [(f"[पाठभेद ({w}): {v}]", f"[वर्तनी-भेद ({w}): {v}]") for w, v in [
    ("Syā.", "sañcetayitattaṃ"), ("Sī.", "diṭṭhivisūkāyitaṃ"), ("Syā.", "uparimaṃ"), ("Bahūsu", "rūpā"),
    ("Syā.", "nīvaraṇāni"), ("Syā.", "sabbeva")]]
SUB.append(("अभौतिक लोक के चार ध्यान [वर्तनी-भेद (Sī., Syā.): arūpajjhānāni], सोलह गुना",
            "अभौतिक लोक के चार ध्यान, सोलह गुना"))
total = {}
for P in FILES:
    t = P.read_text(encoding="utf-8"); t0 = t
    for a, b in SUB:
        c = t.count(a)
        assert c <= 1, (P.name, a, c)
        total[a] = total.get(a, 0) + c
        t = t.replace(a, b)
    if t != t0:
        print(f"{P.relative_to(REPO)}: changed")
        if "--write" in sys.argv:
            P.write_text(t, encoding="utf-8", newline="")
for a, c in total.items():
    print(f"  {c}x  {a}")
