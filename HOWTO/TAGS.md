# TAGS: tags y la pestaña "Temas"

Cada página puede llevar tags en el encabezado (front matter). Se muestran al
pie de la página como links a la pestaña **Temas** (`docs/tags.md`), que
tiene:

* arriba, una **nube** con todos los tags y cuántas páginas tiene cada uno
  (plantilla `overrides/fragments/tags/cloud/listing.html`, estilos `.nube`
  en `docs/stylesheets/extra.css`);
* abajo, la **lista** A–Z: cada tag con sus páginas.

Las dos se generan solas a partir de los marcadores
`<!-- material/tags ... -->`.

## Qué es un tag

Un tag conecta **todas las páginas que mencionan algo relevante**: un tema
(alineamientos), un software (BLAST, FASTA), un algoritmo (Smith-Waterman),
una base de datos, etc. Los docentes eligen los tags de cada teórica y
práctico. No hace falta poner un tag de sección (`teoricas`, `practicos`):
eso ya lo dice la pestaña. Tampoco agrupar por tipo (`software/BLAST`): el
tag sirve justamente para cruzar temas.

## Poner tags a una página

Los tags son libres: se escriben directamente en la página, sin lista previa.

```markdown
---
title: "Teórica 3: Búsquedas de secuencias en bases de datos"
tags:
  - búsqueda por similitud
  - BLAST
  - FASTA
---
```

Convenciones:

* software, bases de datos y siglas con su nombre oficial: `BLAST`,
  `Clustal Omega`, `UniProt`, `HMM`;
* conceptos en minúscula y en castellano, en plural si corresponde:
  `alineamientos`, `matrices de sustitución`;
* si `title` lleva `: `, va entre comillas (si no, el YAML es inválido).

En la lista de Temas, la página aparece con el nombre que tiene en el `nav:`
de `mkdocs.yml`. El `title` es el texto de la pestaña del navegador.

## Revisar los tags (antes de cada cursada)

Como cada uno escribe sus tags, aparecen variantes (`blast` / `BLAST`,
`alineamiento` / `alineamientos`, `quimioinformatica` sin tilde). Ojo: `blast`
y `BLAST` quedan como dos tags distintos con el mismo link, y uno de los dos
no anda. El script `scripts/tags_report.py` los detecta:

```bash
# reporte en Markdown
uv run python scripts/tags_report.py > /tmp/tags.md
```

El reporte tiene:

1. **Posibles duplicados**: tags iguales salvo mayúsculas, acentos o
   separadores, singular/plural, o muy parecidos (errores de tipeo). Con el
   comando sugerido para unificarlos.
2. **Tags de una sola página**: pueden estar bien, o ser variantes de otro.
3. **Páginas con tags que no están en el menú** (ver abajo).
4. La tabla de todos los tags con sus páginas.

Para unificar, decidir el nombre y renombrar en todas las páginas (cambia
solo la lista `tags:` del encabezado). Primero con `--dry-run` para ver qué
cambiaría:

```bash
uv run python scripts/tags_report.py --dry-run \
    --rename "blast=BLAST" --rename "alineamiento=alineamientos"
uv run python scripts/tags_report.py \
    --rename "blast=BLAST" --rename "alineamiento=alineamientos"
```

Después, `uv run zensical serve` y revisar la pestaña Temas.

## Páginas fuera del menú

Las páginas que no están en el `nav:` (borradores, TPs viejos comentados,
`resumen.md`) **no deben llevar tags**: igual se generan y aparecerían en
Temas. Las carpetas `old_*/` y `88_BU/` están en `exclude_docs` y no cuentan.
Al volver a poner una página en el menú, agregarle sus tags.
