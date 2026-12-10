# DOCENTES: página del equipo docente

`docs/info/docentes.md` muestra una tarjeta por persona, agrupadas por cargo,
con foto circular (borde con el color del año). Sin foto se muestran las
iniciales. Estilos en `docs/stylesheets/extra.css` (clases `.foto`,
`.foto-iniciales`, `.grid.cards.docentes`).

## Agregar una foto

1. Guardar la foto cuadrada (≥ 400 px, < 200 KB), centrada en la cara, en
   `docs/img/docentes/<apellido>.jpg`.
2. En `docs/info/docentes.md`, reemplazar la línea de iniciales

    ```markdown
    -   <span class="foto foto-iniciales">NA</span>
    ```

    por

    ```markdown
    -   ![Nombre Apellido](../img/docentes/apellido.jpg){ .foto .off-glb }
    ```

## Agregar una persona

Copiar una tarjeta dentro del bloque
`<div class="grid cards docentes" markdown>` del cargo que corresponda:
iniciales (o foto), `**Nombre**` y el cargo en la línea siguiente.
