# Dattasoft by Infoxpert — Landing Page

Sitio estático (HTML + Tailwind CDN) desplegado en DigitalOcean App Platform con `deploy_on_push` sobre la rama `main`.

## Administrar la sección de Promociones

La sección "Promociones Exclusivas" de `index.html` se carga en tiempo de ejecución desde [`promociones.json`](promociones.json). Para modificarla se usa el script `admin_promociones.py`, que edita ese archivo de forma local (sin backend, sin contraseña).

### Requisitos

- Python 3 (no requiere dependencias externas).

### Uso

```bash
python3 admin_promociones.py
```

Esto abre un menú interactivo:

```
=== Administrar promociones.json ===
1. Listar promociones
2. Agregar promoción
3. Editar promoción
4. Eliminar promoción
5. Salir
```

- **1. Listar promociones** — muestra todas las promociones actuales con su `id`, badge, descripción, CTA y link.
- **2. Agregar promoción** — pide título, badge, color del badge, ícono (nombre de [Lucide](https://lucide.dev/icons/)), descripción, texto del botón y link. Sugiere automáticamente un `id` (slug) a partir del título; puedes aceptarlo o escribir el tuyo.
- **3. Editar promoción** — pide el `id` de la promoción a modificar y permite actualizar cualquier campo. Deja el campo en blanco para conservar el valor actual.
- **4. Eliminar promoción** — pide el `id` y confirma antes de borrar.

El script valida que cada promoción tenga los 8 campos requeridos antes de guardar, para no romper el JSON que consume `index.html`. Además, al capturar no acepta campos vacíos y solo acepta los colores de badge listados abajo; si el valor no es válido, vuelve a preguntar.

### Estructura de `promociones.json`

El archivo es un **array de objetos**, uno por cada tarjeta de promoción. Cada objeto tiene exactamente estos 8 campos:

| Campo | Tipo | Qué representa | Ejemplo |
|---|---|---|---|
| `id` | string | Identificador único (slug) — se usa para editar/eliminar. No debe repetirse. | `"descuento-20"` |
| `badge` | string | Texto de la etiqueta pequeña en la esquina de la tarjeta. | `"SIN COSTO"` |
| `badgeColor` | string | Clase Tailwind del color de fondo de esa etiqueta. Solo se aceptan los 4 valores listados abajo. | `"bg-blue-600"` |
| `icon` | string | Nombre del ícono de [Lucide](https://lucide.dev/icons/) que se muestra en el círculo azul. | `"gift"` |
| `titulo` | string | Título grande de la tarjeta. | `"Implementación Inicial"` |
| `descripcion` | string | Texto explicativo debajo del título. | `"Comienza a utilizar tu sistema..."` |
| `cta` | string | Texto del botón/enlace de la tarjeta. | `"Solicitar promoción"` |
| `link` | string | Destino del botón — normalmente `"#contacto"` para llevar al formulario. | `"#contacto"` |

Ejemplo de un objeto completo:

```json
{
  "id": "implementacion-inicial",
  "badge": "SIN COSTO",
  "badgeColor": "bg-blue-600",
  "icon": "gift",
  "titulo": "Implementación Inicial",
  "descripcion": "Comienza a utilizar tu sistema CONTPAQi® con una implementación guiada por nuestros especialistas.",
  "cta": "Solicitar promoción",
  "link": "#contacto"
}
```

`index.html` recorre este array con `fetch('promociones.json')` + `.map()` e inyecta cada objeto en el HTML de una tarjeta, por eso los 8 campos deben estar siempre presentes y con esos nombres exactos (`camelCase` en `badgeColor`, minúsculas en el resto).

Cómo se traduce esto al CRUD del script:

- **Crear** → agrega un nuevo objeto al final del array con los 8 campos.
- **Leer** → recorre el array y muestra `id`, `titulo`, `badge`, `descripcion`, `cta` y `link` de cada objeto.
- **Actualizar** → busca el objeto cuyo `id` coincide y reemplaza los campos indicados.
- **Eliminar** → busca el objeto por `id` y lo quita del array.

### Colores de badge disponibles

- `bg-blue-600`
- `bg-green-600`
- `bg-amber-500`
- `bg-purple-600`

### Publicar los cambios

Después de editar con el script:

```bash
git add promociones.json
git commit -m "Actualiza promociones"
git push
```

`deploy_on_push` redeploya el sitio automáticamente y los cambios quedan visibles para todos los visitantes en minutos.
