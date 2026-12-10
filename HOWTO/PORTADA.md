# PORTADA: página de inicio

La portada (`docs/index.md`) es texto + una imagen: código de la materia,
título, chips (p. ej. materia de grado, presencial, teórico-práctico),
botones (Inscripción, Programa, Cronograma) y, si se quiere, el logo de la
unidad académica a la izquierda; la imagen a la derecha (debajo, en
pantallas chicas). Estilos en `docs/stylesheets/extra.css` (sección
"portada"). Los colores de chips y botones salen de la paleta del año (ver
[PALETA.md](PALETA.md)), así que no hay que tocar nada al cambiar de año.

## Imágenes (`docs/img/inicio/`)

* La imagen de la derecha (p. ej. una foto del campus): recorte 3:2 a
  1200×800. La plantilla trae `portada.svg` como ejemplo.
* Logo (opcional): una versión con texto negro (modo claro) y otra con texto
  blanco (modo oscuro). El tema elige con `#only-light` / `#only-dark` al
  final de la URL:

    ```markdown
    ![Nombre](img/inicio/logo.png#only-light){ .inicio-logo .off-glb }
    ![Nombre](img/inicio/logo-blanco.png#only-dark){ .inicio-logo .off-glb }
    ```

Las fotos originales grandes no van al repo: subir solo versiones reducidas
(~1200 px, < 200 KB). Si se usan imágenes de stock, que tengan licencia libre
(Unsplash, Pexels, dominio público) y anotar la fuente en el comentario al
principio de `index.md`.

## Botones

Son links de Markdown con clases del tema, en orden Inscripción, Programa,
Cronograma:

```markdown
[Inscripción](info/inscripcion.md){ .md-button .md-button--primary }
[Programa](info/contenidos.md){ .md-button }
[Cronograma](info/cronograma.md){ .md-button }
```

`.md-button--primary` (relleno) va en uno solo, el "empezar acá":

* **Antes de la cursada:** Inscripción (como está arriba).
* **Cuando empieza la cursada:** mover `.md-button--primary` de Inscripción
  a Cronograma.
