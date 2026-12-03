"""Read-only: what is attached to the pi-1 subtitle editions (anything a content patch could move)."""
import sys, time, json
sys.path.insert(0, "4-SYSTEM/Skills/library-upload/scripts")
from webuddhist import envs
from webuddhist.api import Client, ApiError
ED = {"testing": {"hi": "lkIzYLkgWHPkGJ3J7xHul", "mr": "QOvaGYVK6IVuqppsOBcy1", "en": "Cjo4XWTtojEIDTBoUV2NU"},
      "prod": {"hi": "jMfBXf76IMTMETbHKQHb7", "mr": "Gk0RU5pnYtpzvW40neXVK", "en": "jmEnobZUU91yucW0YSoW1"}}
def get(c, p, n=6):
    for i in range(n):
        try: return c.get(p)
        except ApiError as e:
            if e.status in (500, 502, 503, 504) and i < n - 1: time.sleep(3 * (i + 1)); continue
            return f"HTTP {e.status}"
for env in ED:
    c = Client(envs.get(env))
    o = get(c, "/openapi.json")
    ep = [k for k, v in o["paths"].items() if k.startswith("/v2/editions/{edition_id}/") and "get" in v and k.count("{") == 1]
    print("==", env, [e.split("}/")[1] for e in ep])
    for lang, e in ED[env].items():
        row = []
        for k in ep:
            name = k.split("}/")[1]
            if name in ("content", "content/url", "segmentation", "segmentation/segments"): continue
            r = get(c, k.replace("{edition_id}", e) + "?limit=5" if name != "related" else k.replace("{edition_id}", e))
            if r is None: row.append(f"{name}: none")
            elif isinstance(r, str): row.append(f"{name}: {r}")
            elif isinstance(r, list): row.append(f"{name}: {len(r)}")
            else:
                n = r.get("total", len(r.get("items", r.get("sections", []) or [])) if any(x in r for x in ("items", "sections")) else "object " + ",".join(list(r)[:6]))
                row.append(f"{name}: {n}{'+' if r.get('has_more') else ''}")
        print("  ", lang, e, "|", "; ".join(row), flush=True)
