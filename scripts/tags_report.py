#!/usr/bin/env python3
"""Reporte de tags del sitio: duplicados probables, tags de una sola página y
páginas fuera del menú con tags. Opcionalmente unifica tags (--rename).

Uso (desde la raíz del repo, ver HOWTO/TAGS.md):
    uv run python scripts/tags_report.py                 # reporte en Markdown
    uv run python scripts/tags_report.py > tags.md       # guardarlo
    uv run python scripts/tags_report.py --rename "blast=BLAST" --dry-run
    uv run python scripts/tags_report.py \
        --rename "blast=BLAST" --rename "alineamiento=alineamientos"
"""
import argparse
import difflib
import fnmatch
import re
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
SIMILARITY = 0.85  # difflib: 1.0 = idénticos

FRONT_MATTER = re.compile(r"\A---[ \t]*\n(.*?\n)---[ \t]*\n", re.S)
TAGS_BLOCK = re.compile(r"^tags:[ \t]*\n((?:[ \t]+-.*\n)*)", re.M)


# --- mkdocs.yml -------------------------------------------------------------

class _Loader(yaml.SafeLoader):
    """SafeLoader que ignora tags como !!python/name (emoji, etc.)."""


_Loader.add_multi_constructor("", lambda loader, suffix, node: None)


def load_config():
    text = (ROOT / "mkdocs.yml").read_text(encoding="utf-8")
    return yaml.load(text, Loader=_Loader)


def excluded_patterns(config):
    lines = (config.get("exclude_docs") or "").splitlines()
    lines = [ln.strip() for ln in lines]
    return [ln for ln in lines if ln and not ln.startswith("#")]


def is_excluded(rel, patterns):
    """Sintaxis tipo .gitignore, lo suficiente para exclude_docs."""
    parts = rel.split("/")
    for pat in patterns:
        if pat.endswith("/"):
            name = pat.rstrip("/")
            if "/" in name:
                if rel.startswith(name + "/"):
                    return True
            elif any(fnmatch.fnmatch(d, name) for d in parts[:-1]):
                return True
        elif "/" in pat:
            if fnmatch.fnmatch(rel, pat.lstrip("/")):
                return True
        elif any(fnmatch.fnmatch(p, pat) for p in parts):
            return True
    return False


def nav_pages(nav):
    pages = set()
    if isinstance(nav, str):
        pages.add(nav)
    elif isinstance(nav, list):
        for item in nav:
            pages |= nav_pages(item)
    elif isinstance(nav, dict):
        for value in nav.values():
            pages |= nav_pages(value)
    return pages


# --- páginas ----------------------------------------------------------------

def read_page(path):
    """Texto con \\n, y si el archivo original usaba \\r\\n."""
    raw = path.read_bytes().decode("utf-8")
    return raw.replace("\r\n", "\n"), "\r\n" in raw


def page_tags(text):
    m = FRONT_MATTER.match(text)
    if not m:
        return []
    try:
        meta = yaml.load(m.group(1), Loader=_Loader) or {}
    except yaml.YAMLError as e:
        print(f"aviso: front matter inválido: {e}", file=sys.stderr)
        return []
    tags = (meta.get("tags") if isinstance(meta, dict) else None) or []
    if isinstance(tags, str):
        tags = [tags]
    return [str(t).strip() for t in tags if str(t).strip()]


def collect(patterns):
    """{tag: [páginas]} para las páginas que se publican."""
    tags = defaultdict(list)
    for path in sorted(DOCS.rglob("*.md")):
        rel = path.relative_to(DOCS).as_posix()
        if is_excluded(rel, patterns):
            continue
        text, _ = read_page(path)
        for tag in dict.fromkeys(page_tags(text)):
            tags[tag].append(rel)
    return tags


# --- similitud --------------------------------------------------------------

def normalize(tag):
    """Sin mayúsculas, acentos ni separadores (-, _, espacios)."""
    s = unicodedata.normalize("NFKD", tag.casefold())
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[\s_\-./]+", " ", s).strip()


def singular(norm):
    """Plural simple en castellano/inglés: palabra por palabra, -es / -s."""
    words = []
    for w in norm.split():
        if len(w) > 4 and w.endswith("es"):
            w = w[:-2]
        elif len(w) > 3 and w.endswith("s"):
            w = w[:-1]
        words.append(w)
    return " ".join(words)


def similar(a, b):
    na, nb = normalize(a), normalize(b)
    if na == nb:
        return "mayúsculas/acentos/separadores"
    if singular(na) == singular(nb):
        return "singular/plural"
    if difflib.SequenceMatcher(None, na, nb).ratio() >= SIMILARITY:
        return "parecidos (¿error de tipeo?)"
    return None


def duplicate_groups(tags):
    """Agrupa tags parecidos (componentes conexas)."""
    names = sorted(tags, key=str.casefold)
    parent = {t: t for t in names}

    def find(t):
        while parent[t] != t:
            parent[t] = parent[parent[t]]
            t = parent[t]
        return t

    reasons = defaultdict(set)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            why = similar(a, b)
            if why:
                ra, rb = find(a), find(b)
                parent[rb] = ra
                reasons[(a, b)].add(why)
    groups = defaultdict(list)
    for t in names:
        groups[find(t)].append(t)
    out = []
    for members in groups.values():
        if len(members) < 2:
            continue
        why = sorted({w for (a, b), ws in reasons.items()
                      if a in members for w in ws})
        out.append((members, why))
    return out


# --- reporte ----------------------------------------------------------------

def report(tags, nav):
    order = sorted(tags, key=str.casefold)
    pages_with_tags = sorted({p for ps in tags.values() for p in ps})
    print("# Reporte de tags\n")
    print(f"{len(order)} tags en {len(pages_with_tags)} páginas.\n")

    print("## Posibles duplicados\n")
    groups = duplicate_groups(tags)
    if not groups:
        print("Ninguno.\n")
    for members, why in groups:
        # el más usado; si empatan, el que tiene mayúsculas o acentos
        # (suele ser el nombre oficial)
        def rank(t):
            marks = sum(c.isupper() or not c.isascii() for c in t)
            return (len(tags[t]), marks, t)
        best = max(members, key=rank)
        variants = ", ".join(f"`{t}` ({len(tags[t])})" for t in members)
        print(f"- {variants}: {'; '.join(why)}")
        others = [t for t in members if t != best]
        cmd = " ".join(f'--rename "{t}={best}"' for t in others)
        print(f"    - sugerido: `{cmd}`")
    print()

    print("## Tags de una sola página\n")
    print("Pueden estar bien (todavía nadie más los usa) "
          "o ser candidatos a unificar.\n")
    singles = [t for t in order if len(tags[t]) == 1]
    for t in singles:
        print(f"- `{t}`: {tags[t][0]}")
    if not singles:
        print("Ninguno.")
    print()

    print("## Páginas con tags que no están en el menú\n")
    print("Aparecen igual en Temas. Sacarles los tags "
          "o agregarlas al `nav:` de mkdocs.yml.\n")
    outside = [p for p in pages_with_tags if p not in nav and p != "tags.md"]
    for p in outside:
        print(f"- {p}")
    if not outside:
        print("Ninguna.")
    print()

    print("## Todos los tags\n")
    print("| tag | páginas | dónde |\n|---|---|---|")
    for t in order:
        print(f"| `{t}` | {len(tags[t])} | {', '.join(tags[t])} |")


# --- renombrar --------------------------------------------------------------

def yaml_item(tag):
    """Un ítem de lista YAML; entre comillas si hace falta."""
    plain = yaml.safe_dump([tag], allow_unicode=True,
                           default_flow_style=False).strip()
    return plain[2:] if plain.startswith("- ") else tag


def rename(mapping, patterns, dry_run):
    changed = 0
    for path in sorted(DOCS.rglob("*.md")):
        rel = path.relative_to(DOCS).as_posix()
        if is_excluded(rel, patterns):
            continue
        text, crlf = read_page(path)
        fm = FRONT_MATTER.match(text)
        if not fm:
            continue
        old = page_tags(text)
        if not any(t in mapping for t in old):
            continue
        new = list(dict.fromkeys(mapping.get(t, t) for t in old))
        block = "tags:\n" + "".join(f"  - {yaml_item(t)}\n" for t in new)
        body = TAGS_BLOCK.sub(lambda m: block, fm.group(1), count=1)
        out = text[:fm.start(1)] + body + text[fm.end(1):]
        print(f"{rel}: {old} -> {new}")
        changed += 1
        if not dry_run:
            if crlf:
                out = out.replace("\n", "\r\n")
            path.write_bytes(out.encode("utf-8"))
    verb = "cambiarían" if dry_run else "cambiaron"
    print(f"\n{changed} páginas {verb}.")


def main():
    ap = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument(
        "--rename", action="append", default=[], metavar="VIEJO=NUEVO",
        help="reemplazar un tag en todas las páginas (se puede repetir)")
    ap.add_argument(
        "--dry-run", action="store_true",
        help="con --rename: mostrar sin escribir")
    args = ap.parse_args()

    config = load_config()
    patterns = excluded_patterns(config)
    if args.rename:
        mapping = {}
        for item in args.rename:
            old, sep, new = item.partition("=")
            if not sep or not old.strip() or not new.strip():
                ap.error(f"--rename espera VIEJO=NUEVO: {item!r}")
            mapping[old.strip()] = new.strip()
        rename(mapping, patterns, args.dry_run)
    else:
        report(collect(patterns), nav_pages(config.get("nav")))


if __name__ == "__main__":
    main()
