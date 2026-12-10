# KIT: estructura común de los sitios de cursos

Los sitios de cursos del Área Bioinformática (IIB-UNSAM) comparten una
estructura y un "kit" de archivos comunes. La fuente del kit es el repo
`curso-zensical-template`. Este archivo lo leen los docentes y también el
asistente (el `CLAUDE.md` de cada sitio lo importa).

## Kit y contenido

- **Kit:** iguales en todos los sitios. La lista está en `kit.txt` del
  template: workflow, `overrides/`, `extra.css`, `paletas/`,
  `javascripts/`, `scripts/tags_report.py` y estas guías (`HOWTO/`). No se
  editan en un sitio: se mejoran en el template y se copian con
  `scripts/sync-kit.sh` (ver abajo).
- **Contenido del curso:** propio de cada sitio. `mkdocs.yml` (nombre, URL,
  menú, paleta activa), todo `docs/` salvo los archivos del kit,
  `README.md`, `HOWTO/README.md`, `CLAUDE.md`, `pyproject.toml` y `uv.lock`.
- **Estilos propios:** `docs/stylesheets/sitio.css`, cargado después de
  `extra.css` en `extra_css`. Lo que un sitio necesite de más (una clase,
  un ícono) va ahí, nunca en `extra.css`, que se pisa al sincronizar.

## Mapa de un sitio

- `mkdocs.yml`: toda la configuración (Zensical lee mkdocs.yml; no usar
  `zensical.toml`). Tema `material` con `variant: classic`, plugins, menú
  (`nav:`), `exclude_docs`, paleta activa (`extra_css`).
- `docs/`: todo lo que se publica.
- `overrides/`: plantillas propias del tema (`theme.custom_dir`), p. ej. la
  nube de tags.
- `docs/stylesheets/`: `extra.css` (kit: portada, docentes, tags, alias de
  admonitions), `paletas/<año>-<nombre>.css` (ver `HOWTO/PALETA.md`) y
  `sitio.css` (estilos propios del sitio).
- `docs/javascripts/`: tablas ordenables (tablesort) y MathJax.
- `scripts/`: herramientas para docentes (`tags_report.py`).
- `HOWTO/`: guías para docentes, en castellano.
- `pyproject.toml`, `uv.lock`, `.python-version`: entorno con uv; la versión
  de zensical está fijada a propósito.
- `.github/workflows/docs.yml`: cada push solo verifica que el sitio se
  genere; publicar es manual (Actions > docs > Run workflow en `main`, o
  `gh workflow run docs`).
- `site/`: salida generada, ignorada por git.

## Tres tipos de contenido

1. **Contenido del curso (técnico)**, escrito por cada docente
   responsable: `docs/teoricas/<N>-Teorica-<Número>/index.md`,
   `docs/practicos/TPxx_<Tema>/index.md`,
   `docs/instructivos/<tema>/index.md`, con imágenes, PDFs y datos en la
   carpeta de cada página. No cambiar texto, rutas ni `nav:` sin preguntar.
2. **Información administrativa**, cambia en cada cursada: `docs/index.md`
   (portada, ver `HOWTO/PORTADA.md`) y `docs/info/` (acerca, inscripción,
   programa, cronograma, evaluación, docentes, cómo llegar). Revisar fechas,
   formularios, docentes y el año del copyright al preparar una cursada.
3. **Para docentes, no se publica:** `README.md`, `HOWTO/`, `CLAUDE.md`,
   `scripts/` y la parte técnica (`mkdocs.yml`, `overrides/`,
   `docs/stylesheets/`, `docs/javascripts/`).

## Qué se publica

- El `nav:` define el menú. Una entrada comentada es una página guardada:
  sigue en el repo y se genera, pero no aparece en el menú.
- Todo `.md` de `docs/` se genera salvo lo que está en `exclude_docs`
  (copias de respaldo y versiones viejas: `old_*/`, `88_BU/`). No borrarlas
  sin preguntar.
- Tags libres en el front matter, índice en la pestaña Temas
  (`docs/tags.md`). Las páginas fuera del menú no llevan tags. Ver
  `HOWTO/TAGS.md`.

## Cómo trabajar

- Ver el sitio: `uv sync` (una vez) y `uv run zensical serve`
  (http://localhost:8000). Verificar: `uv run zensical build` sin errores
  (es lo que corre el CI).
- **Nunca hacer commit, push ni publicar sin que lo pidan.** Hacer los
  cambios y decir qué agregar con `git add`. Trabajo grande, en una rama.
- No tocar trabajo sin commitear de otros docentes; preguntar antes.
- Puede haber archivos con fin de línea CRLF: los scripts de edición leen y
  escriben bytes para no cambiar todas las líneas.
- Front matter: si `title` lleva `: `, va entre comillas. Atributos
  `{ ... }` sin comas entre ellos y `data-toc-label='X'` sin espacios
  alrededor del `=`; si no, Zensical no genera el sitio (ver
  `HOWTO/MIGRAR.md` en el template).
- El nombre de una página en el menú y en Temas sale del `nav:`; el `title`
  del front matter es el texto de la pestaña del navegador.

## Formato del texto: legible en una terminal

Todo el contenido tiene que leerse cómodo en una terminal (vim/nvim,
`less`, `git diff`): **cortar las líneas a 78 caracteres como máximo**, en
Markdown, `mkdocs.yml`, scripts, plantillas y CSS.

- Párrafos: corte duro (hard wrap) a 78 columnas.
- Listas: cortar también los ítems. Las líneas de continuación van
  alineadas con el texto del ítem (sangría colgante), como esta.
- Bloques de código y comandos: cortar los comandos largos con `\` al final
  de la línea; los comentarios largos, en varias líneas `#`.
- Tablas: si las filas pasan de 78, preferir una lista.
- Excepciones: una URL o ruta que no se puede partir, y los casos donde
  cortar rompe la sintaxis (una línea de YAML, una cadena literal).

Para revisar: `awk 'length > 78 {print FILENAME ":" FNR}' archivo.md`

## Actualizar el kit de un sitio

Las mejoras al kit se hacen en el template (o en un sitio y se pasan al
template). Para llevarlas a un sitio, desde el template:

```bash
cd <sitio> && git switch -c kit-sync     # nunca directo en main
cd ../curso-zensical-template
scripts/sync-kit.sh ../<sitio>
```

El script copia los archivos de `kit.txt`, muestra qué cambió y avisa si a
la configuración del sitio le falta algo que el kit necesita (tags,
`custom_dir`, paleta). Revisar con `git diff`, generar el sitio y commitear.
