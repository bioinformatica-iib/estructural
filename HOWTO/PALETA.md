# PALETA: colores del año

Cada año el sitio cambia de colores siguiendo el color Pantone del año o algun
color que nosotros elijamos. Las paletas de colores están en un CSS (un
archivo por año), en `docs/stylesheets/paletas/`:

* `2026-aqua-splash.css`: la paleta de 2026 (Aqua Splash).
* Puede haber paletas de años anteriores (p. ej. `2024-peach-fuzz.css`):
  quedan de referencia, solo se carga la que está en `mkdocs.yml`.

`mkdocs.yml` usa `primary: custom` y `accent: custom` (no hace falta
tocarlos) y carga la paleta en `extra_css`:

```yaml
extra_css:
  # paleta del año: cambiar esta línea
  - stylesheets/paletas/2026-aqua-splash.css
  - stylesheets/extra.css
```

## Cambiar de año

1. Copiar la paleta del año anterior:

    ```bash
    cd docs/stylesheets/paletas
    cp 2026-aqua-splash.css 2027-<nombre>.css
    ```

2. En el archivo nuevo, editar la **CAPA 1**: los 8 colores (`--pantone-*`)
   y sus derivados (`-ink`, `-tint`, `-dark`, `-light`). `--pantone-anio` es
   el color del año y va de fondo en el header.
3. Si hace falta, ajustar la **CAPA 2** (qué color va en cada rol: links,
   hover, footer, admonitions; ver la lista de abajo). Si el color del año
   es oscuro, el texto del header puede ser blanco: cambiar
   `--md-primary-bg-color`.
4. Cambiar la línea de `extra_css` en `mkdocs.yml`.
5. Probar con `uv run zensical serve`, en modo claro y oscuro (botón al lado
   de la búsqueda).

## Roles (2026)

Modo claro → modo oscuro:

* **Header y pestañas:** Aqua Splash, texto `#143d4f` → igual.
* **Links:** Sea of Belize → Aqua Splash.
* **Hover / foco:** Tibetan Red → Spice Route (aclarado).
* **Footer:** Tibetan Red, texto blanco → igual.
* **Código / `==marcado==`:** Temple Gray (tinte) / Palm → default / Palm.
* **Admonitions** (en oscuro, versiones aclaradas):
    * note, info, abstract: Belize
    * tip, success, hint, important, idea, done: Palm
    * question, example: Tiger's Eye
    * warning, attention, caution: Sudan Brown
    * danger, failure, bug: Tibetan Red
    * quote: Temple Gray
* **Clases de color** (en oscuro, versiones aclaradas):
    * `.blue_text` (teóricas): Belize
    * `.green_text` (prácticas, True): Palm oscuro
    * `.orange_text` (avisos): Sudan Brown
    * `.red_text` (exámenes, False): Tibetan Red
* **Checkboxes `[x]`:** Palm oscuro → Palm.

Los valores de las clases de color (`--c-*`) también están en el CSS de la
paleta; `extra.css` solo define las clases.

Zensical no estiliza los alias de admonitions de Material (`attention`,
`important`, `hint`, `idea`, `done`, ...). El color lo da la paleta y el ícono
lo da `extra.css`.

## Contraste (accesibilidad)

Regla WCAG: el texto necesita contraste **≥ 4.5:1** con su fondo; los íconos
y bordes, **≥ 3:1**. Los colores claros (p. ej. Aqua Splash, Palm, Temple
Gray) **no** sirven como texto sobre blanco, ni con texto blanco encima: hay
que usar un derivado más oscuro. Para verificar:

```bash
python3 - <<'EOF'
def L(h):
    c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4
         for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
def contraste(a, b):
    x, y = sorted([L(a), L(b)], reverse=True)
    return round((x + 0.05) / (y + 0.05), 2)
# (texto, fondo); 1e2129 es el fondo del modo oscuro
pares = [("143d4f", "83ced0"), ("2a6c98", "ffffff"),
         ("83ced0", "1e2129"), ("ffffff", "782b39"), ("7a7a2e", "ffffff")]
for t, f in pares:
    print(t, "sobre", f, contraste(t, f))
EOF
```

Referencia: https://zensical.org/docs/setup/colors/
