# estructural

Sitio web del curso "Bioinformática aplicada al análisis de estructura,
interacciones y diseño de proteínas" (Bioinformática Estructural), del Área
Bioinformática del IIB-UNSAM. Se publica en GitHub Pages:
https://bioinformatica-iib.github.io/estructural/

Estructura, tipos de contenido, reglas de trabajo y formato (78 columnas),
comunes a todos los sitios de cursos:

@HOWTO/KIT.md

## Propio de este sitio

- Los archivos del kit vienen de `curso-zensical-template` (carpeta
  hermana): no editarlos acá sin llevar el cambio al template. Los estilos
  propios del sitio están en `docs/stylesheets/sitio.css`.
- A diferencia del template, las páginas de información están en la raíz
  de `docs/` (`acerca.md`, `inscripcion.md`, `contenidos.md`,
  `cronograma.md`, `docentes.md`, `evaluacion.md`, `como_llegar/`), no en
  `docs/info/`.
- Teóricas en `docs/teoricas/teoricaN/`, prácticos en
  `docs/practicos/<tema>/`; datos para los TPs en `docs/materiales/`.
- Tags: por ahora solo en páginas de información, con variantes para
  unificar (`scripts/tags_report.py`); los docentes definen los de
  teóricas y prácticos.
