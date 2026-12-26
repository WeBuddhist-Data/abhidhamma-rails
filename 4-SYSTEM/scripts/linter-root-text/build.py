from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

from constants import SCHEMA_FIELDS, LANG_TAG_MAP, LANGUAGE_VALUES
from validate import validate_text_input, resolve_language

OUTPUT_DIR = Path(__file__).parent / "output"

_WYLIE_RE = __import__('re').compile(r"'[a-zA-Z]")


def _relative_source(path):
    """Return path relative to the vault root, using forward slashes. A file outside the vault gives its
    name only: the output is committed, so it must never hold a path of someone's computer."""
    resolved = Path(path).resolve()
    try:
        return resolved.relative_to(Path(__file__).resolve().parents[3]).as_posix()
    except ValueError:
        return resolved.name


def _title_lang_key(data):
    """Plain language code used to key title/alt_titles (e.g. sa, pi, bo).

    Uses lang_tag, or the resolved `language` when lang_tag is not set. Titles
    are kept in whatever script they are written in.
    """
    vault_tag = data.get("lang_tag") or ""
    if vault_tag:
        return LANG_TAG_MAP.get(vault_tag, vault_tag)
    raw_lang = data.get("language")
    if isinstance(raw_lang, str) and raw_lang.strip():
        code, _ = resolve_language(raw_lang)
        if code:
            return code
    return "default"


def _wylie_to_unicode(text, lang_tag):
    if lang_tag != "bo":
        return text
    if not text or any("ༀ" <= c <= "࿿" for c in text):
        return text
    if not _WYLIE_RE.search(text):
        return text
    try:
        import pyewts as _pyewts
        converter = _pyewts.pyewts()
        converted = converter.toUnicode(text)
        if converted and converted.strip():
            return converted
    except ImportError:
        pass
    return text


def _base_lang_key(key):
    """Reduce a script-suffixed key of a known language to its base code.

    sa-x-iast -> sa, pi-x-iast -> pi. Keys that are themselves known codes, or
    whose base is not a known language, are returned unchanged.
    """
    if not isinstance(key, str) or "-" not in key or key in LANGUAGE_VALUES:
        return key
    base = key.split("-", 1)[0]
    return base if base in LANGUAGE_VALUES else key


def _convert_bo_entry(entry):
    """Normalize a title/alt_title dict.

    Converts bo-x-ewts / bo Wylie values to Tibetan Unicode (key "bo") and
    reduces script-suffixed keys of a known language to the base code.
    """
    if not isinstance(entry, dict):
        return entry
    new_entry = {}
    for k, v in entry.items():
        if k in ("bo-x-ewts", "bo") and isinstance(v, str):
            new_entry["bo"] = _wylie_to_unicode(v, "bo")
            continue
        base = _base_lang_key(k)
        if base != k and base in entry:
            # An explicit base-code entry wins; keep the suffixed one as-is.
            new_entry[k] = v
        else:
            new_entry[base] = v
    return new_entry


def build_text_input(data):
    payload = {}
    vault_tag = data.get("lang_tag") or ""
    person_warnings = []

    for field in SCHEMA_FIELDS:
        if field == "bdrc":
            # Prefer explicit schema key; fall back to vault-only bdrc_work_id.
            payload["bdrc"] = data.get("bdrc") or data.get("bdrc_work_id") or None

        elif field == "title":
            title_obj = {}
            raw = data.get("title")
            if isinstance(raw, str) and raw.strip():
                lang_key = _title_lang_key(data)
                title_obj[lang_key] = raw
            elif isinstance(raw, dict):
                title_obj = dict(raw)
            en_title = data.get("title in English") or data.get("title_in_english")
            if en_title and isinstance(en_title, str) and en_title.strip():
                title_obj["en"] = en_title
            # Convert bo-x-ewts or bo Wylie values to Unicode
            payload["title"] = _convert_bo_entry(title_obj) if title_obj else None

        elif field == "alt_titles":
            # Accepted YAML forms:
            #   alt_titles: "one title"
            #   alt_titles: ["variant a", "variant b"]
            # Both are keyed with the plain language code (sa, pi, …).
            alt = data.get("alt_titles")
            lang_key = _title_lang_key(data)
            if isinstance(alt, str) and alt.strip():
                raw_alts = [{lang_key: alt.strip()}]
            elif isinstance(alt, list):
                raw_alts = []
                for item in alt:
                    if isinstance(item, str) and item.strip():
                        raw_alts.append({lang_key: item.strip()})
                    elif isinstance(item, dict):
                        # legacy {lang: title} objects still accepted
                        raw_alts.append(item)
            else:
                raw_alts = alt
            # Convert bo-x-ewts Wylie to Unicode and reduce script-suffixed keys
            if isinstance(raw_alts, list):
                payload["alt_titles"] = [_convert_bo_entry(e) for e in raw_alts]
            else:
                payload["alt_titles"] = raw_alts

        elif field == "language":
            raw_lang = data.get("language", "")
            if raw_lang:
                code, _ = resolve_language(raw_lang)
                payload["language"] = code or raw_lang
            else:
                payload["language"] = vault_tag if vault_tag in LANGUAGE_VALUES else None

        elif field == "contributions":
            import re as _re
            contribs = list(data.get("contributions") or [])

            def _split_names(raw):
                if not raw:
                    return []
                return [n.strip() for n in _re.split(r"[,;]", str(raw)) if n.strip()]

            author_raw = data.get("author in English") or data.get("author_in_english") or data.get("author")
            translator_raw = data.get("translator in English") or data.get("translator_in_english") or data.get("translator")

            named_roles = (
                [(n, "author") for n in _split_names(author_raw)] +
                [(n, "translator") for n in _split_names(translator_raw)]
            )

            _ID_TAG_RE = _re.compile(r'\[(?P<source>bdrc|op):(?P<id>[^\]]+)\]')

            for name, role in named_roles:
                if name.startswith("[FILL"):
                    continue

                id_match = _ID_TAG_RE.search(name)
                clean_name = _ID_TAG_RE.sub("", name).strip()

                # Detect AI translator:
                # - name is "rails" (system translator)
                # - name is just [op:ID] with no human name before it
                is_ai = (
                    clean_name.lower() == "rails" or
                    (not clean_name and id_match and id_match.group("source") == "op")
                )

                if is_ai:
                    ai_id = id_match.group("id").strip() if id_match else clean_name
                    entry = {"type": "ai", "role": role, "id": ai_id}
                    contribs.append(entry)
                    continue

                entry = {"type": "person", "role": role}

                if id_match:
                    id_source = id_match.group("source")
                    id_value = id_match.group("id").strip()
                    if id_source == "bdrc":
                        entry["bdrc_id"] = id_value
                    else:
                        entry["id"] = id_value
                # No API name lookups: an id must be given in the frontmatter
                # as [bdrc:ID] or [op:ID].
                if not entry.get("id") and not entry.get("bdrc_id"):
                    label = clean_name or name
                    person_warnings.append(
                        f"{role} {label!r} has no [bdrc:ID] or [op:ID] — skipped"
                    )
                    continue

                contribs.append(entry)

            payload["contributions"] = contribs if contribs else None

        elif field == "license":
            payload["license"] = data.get("license")

        elif field in data:
            payload[field] = data[field]

        else:
            payload[field] = None

    payload["_person_warnings"] = person_warnings
    return payload


def write_output(path, doc_info, items):
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    stem = path.stem
    timestamp = datetime.now(timezone.utc).isoformat()
    built = build_text_input(doc_info)
    person_warnings = built.pop("_person_warnings", [])

    if not built.get("alt_titles"):
        items.append(("WARN", "alt_titles: missing — ignored for now"))

    errors = [m for l, m in items if l == "ERROR"]
    infos = [m for l, m in items if l == "INFO"]
    warns = [m for l, m in items if l == "WARN"]

    if not errors:
        out_path = OUTPUT_DIR / f"{stem}.lint.json"
        result = {
            "status": "ok",
            "source": _relative_source(path),
            "validated_at": timestamp,
            "notes": infos,
            "warnings": warns + person_warnings,
            "text_input": built,
        }
    else:
        out_path = OUTPUT_DIR / f"{stem}.lint.errors.json"
        result = {
            "status": "error",
            "source": _relative_source(path),
            "validated_at": timestamp,
            "error_count": len(errors),
            "errors": errors,
            "notes": infos,
            "warnings": warns + person_warnings,
            "resolved": built,
        }

    out_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    return out_path, person_warnings


def write_edition_output(path, doc_info, items):
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    stem = path.stem
    timestamp = datetime.now(timezone.utc).isoformat()

    built = build_text_input(doc_info)
    person_warnings = built.pop("_person_warnings", [])

    if not built.get("alt_titles"):
        items.append(("WARN", "alt_titles: missing — ignored for now"))

    errors = [m for l, m in items if l == "ERROR"]
    infos  = [m for l, m in items if l == "INFO"]
    warns  = [m for l, m in items if l == "WARN"]

    if not errors:
        out_path = OUTPUT_DIR / f"{stem}.lint.json"
        result = {
            "status": "ok",
            "source": _relative_source(path),
            "validated_at": timestamp,
            "notes": infos,
            "warnings": warns + person_warnings,
            "text_input": built,
        }
    else:
        out_path = OUTPUT_DIR / f"{stem}.lint.errors.json"
        result = {
            "status": "error",
            "source": _relative_source(path),
            "validated_at": timestamp,
            "error_count": len(errors),
            "errors": errors,
            "notes": infos,
            "warnings": warns + person_warnings,
            "resolved": built,
        }
    out_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    return out_path, person_warnings


def write_transliteration_output(path, items, info):
    """file_type: transliteration -> output/<stem>.lint.json with a `transliteration`
    block (script, transliteration_of, phonetics_for, root ids) and no text_input:
    a transliteration is an edition of the root text, not a text of its own."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    stem = path.stem
    timestamp = datetime.now(timezone.utc).isoformat()
    errors = [m for l, m in items if l == "ERROR"]
    infos = [m for l, m in items if l == "INFO"]
    warns = [m for l, m in items if l == "WARN"]
    result = {
        "status": "error" if errors else "ok",
        "source": _relative_source(path),
        "validated_at": timestamp,
        "file_type": "transliteration",
    }
    if errors:
        result["error_count"] = len(errors)
        result["errors"] = errors
    result["notes"] = infos
    result["warnings"] = warns
    result["transliteration"] = info
    out_path = OUTPUT_DIR / (f"{stem}.lint.errors.json" if errors else f"{stem}.lint.json")
    out_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    return out_path
