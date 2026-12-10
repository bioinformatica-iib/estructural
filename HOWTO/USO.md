# USO

Breve guía de cómo editar este sitio. Para tablas, código, advertencias,
diagramas, emojis, íconos, etc. ver la
[referencia de Zensical](https://zensical.org/docs/authoring/markdown/).

## Cómo editar y actualizar el sitio

Brevemente:

* Editar `mkdocs.yml` y personalizar (nombre, URL, menú, paleta).
* Crear contenido:
    * llenar la información general (acerca, cronograma, docentes, etc.);
    * seguir el orden de carpetas y subcarpetas para los distintos tipos de
      materiales;
    * crear un archivo `index.md` en cada carpeta y escribir el contenido;
    * poner imágenes (`.svg`, `.png`, `.jpg`) en la misma carpeta, así es
      más fácil linkearlas;
    * poner papers (`.pdf`) y otros materiales en la carpeta del `index.md`
      que los linkea;
    * el menú se define en `mkdocs.yml`, sección `nav`: ahí se muestran u
      ocultan páginas.
* Tags: ver [TAGS.md](TAGS.md).
* Commit al repo: subir los cambios a GitHub, con un mensaje que describa
  los cambios.
* Publicar (ver abajo).

Las líneas de texto se cortan a 78 caracteres como máximo, para que todo se
lea bien en una terminal (vim, `less`, `git diff`).

## Commit al repo

Git maneja dos repositorios: el local, donde trabajamos, y el remoto
(upstream), en GitHub. Una buena rutina para subir cambios, con un mensaje
de commit corto:

```bash
# siempre es una buena idea traer los cambios que haya upstream
# antes de hacer o subir cambios nuevos
git pull

# commit de los cambios al repo local
git add docs/info/cronograma.md
git commit -m "agrego material teórica 5"

# push de los commits locales al repo remoto
git push
```

Y con un mensaje más largo y descriptivo:

```bash
git pull

# describir los cambios
cat > cambios.txt << FIN
Cronograma y teórica 5
   * actualizo fechas del cronograma
   * agrego slides de la teórica 5
FIN

git commit --file cambios.txt

# ver el último commit
git log -n1

git push
```

## Publicar

Hacer push no publica el sitio (GitHub solo verifica que se genere sin
errores). Para publicar: GitHub > Actions > docs > *Run workflow* (rama
`main`), o desde la terminal:

```bash
gh workflow run docs
```

Los cambios aparecen en breve en la dirección del sitio (`site_url` en
`mkdocs.yml`).
