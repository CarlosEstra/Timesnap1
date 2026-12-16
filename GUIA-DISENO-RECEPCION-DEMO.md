# Guía de diseño de TimeSnap

> Sistema visual de referencia para el panel administrativo, registro de empleados, entrada y salida.
>
> Implementación principal: `L:\ia\TimeSnap\dashboardweb\web.html` y `L:\ia\TimeSnap\dashboardweb\web.css`.

---

## 1. Objetivo

TimeSnap debe conservar el lenguaje visual del prototipo de Recepción: navegación oscura, jerarquía tipográfica clara, tarjetas compactas, bordes suaves, radios amplios, controles cómodos, tablas legibles y uso moderado de profundidad.

La única adaptación cromática permitida es esta paleta cerrada:

- `#212121`
- `#EAEAEA`
- `#B86B84`
- `#E0B94F`
- `#DADADA`
- `#FFDF7F`

No se deben introducir colores adicionales en CSS, HTML, JavaScript, SVG, gráficas ni exportaciones.

---

## 2. Identidad visual

### 2.1 Principios

1. Usar `#212121` para navegación, texto principal y acciones fuertes.
2. Usar `#EAEAEA` como fondo general y superficie principal.
3. Usar `#DADADA` para bordes, divisores y superficies neutrales.
4. Usar `#B86B84` para identidad, alertas, acciones destructivas y énfasis secundario.
5. Usar `#E0B94F` para advertencias, foco y estados intermedios.
6. Usar `#FFDF7F` para acciones prioritarias, estados positivos y resaltados suaves.
7. Mantener tarjetas con borde; reservar sombras para modales y elementos flotantes.
8. No comunicar estados únicamente mediante color: añadir texto, icono o etiqueta.

### 2.2 Carácter visual

- Moderno y operativo.
- Compacto sin sacrificar legibilidad.
- Alto contraste en navegación.
- Superficies claras y cálidas.
- Controles redondeados entre `10px` y `16px`.
- Tipografía con títulos fuertes y etiquetas pequeñas en mayúsculas.

---

## 3. Paleta oficial

| Token | Color | Uso |
|---|---:|---|
| `--color-ink` | `#212121` | Texto principal, sidebar, botón oscuro, bordes activos |
| `--color-page` | `#EAEAEA` | Fondo general, tarjetas, inputs y texto inverso |
| `--color-brand` | `#B86B84` | Marca, énfasis, error y acción destructiva |
| `--color-warning` | `#E0B94F` | Advertencias, foco y progreso intermedio |
| `--color-line` | `#DADADA` | Bordes, divisores y superficies neutrales |
| `--color-highlight` | `#FFDF7F` | Acción principal, éxito y selección suave |

### 3.1 Tokens CSS obligatorios

```css
:root {
  --color-ink: #212121;
  --color-page: #EAEAEA;
  --color-brand: #B86B84;
  --color-warning: #E0B94F;
  --color-line: #DADADA;
  --color-highlight: #FFDF7F;
}
```

### 3.2 Mapeo semántico

| Significado | Fondo | Texto/borde |
|---|---:|---:|
| Neutral | `#EAEAEA` | `#212121` |
| Separador | `#DADADA` | `#212121` |
| Activo/positivo | `#FFDF7F` | `#212121` |
| Advertencia | `#E0B94F` | `#212121` |
| Error/destructivo | `#B86B84` | `#EAEAEA` |
| Navegación | `#212121` | `#EAEAEA` |

Las variaciones visuales deben crearse mezclando estos tokens mediante `color-mix()` o usando opacidad; nunca agregando un hexadecimal nuevo.

---

## 4. Tipografía

### 4.1 Familia

- Principal: `Plus Jakarta Sans`.
- Respaldo: `system-ui`, `sans-serif`.
- Código o identificadores: `ui-monospace`, `Menlo`, `monospace`.

```html
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
```

### 4.2 Pesos

| Peso | Uso |
|---:|---|
| `400` | Texto normal y notas |
| `500` | Datos y valores secundarios |
| `600` | Navegación, tabs y etiquetas |
| `700` | Botones, nombres y títulos menores |
| `800` | Marca, KPI, totales y cifras destacadas |

### 4.3 Escala

| Tamaño | Uso |
|---:|---|
| `10–11px` | Etiquetas uppercase, metadatos y encabezados de tabla |
| `12–13px` | Navegación, badges y texto auxiliar |
| `14px` | Texto base e inputs |
| `16–19px` | Títulos de tarjeta, modal y sección |
| `20–24px` | Título de página y KPI |
| `28–34px` | Totales o cifras principales |

```css
.text-page-title {
  font-size: 24px;
  font-weight: 800;
  letter-spacing: -0.03em;
}

.text-label {
  font-size: 10px;
  font-weight: 800;
  letter-spacing: 0.08em;
  text-transform: uppercase;
}
```

---

## 5. Espaciado

| Token | Valor | Uso |
|---|---:|---|
| `--space-1` | `4px` | Separación mínima |
| `--space-2` | `6px` | Label e input |
| `--space-3` | `8px` | Botones y acciones |
| `--space-4` | `10px` | Controles compactos |
| `--space-5` | `12px` | Tarjetas pequeñas |
| `--space-6` | `14px` | Filtros y cajas |
| `--space-7` | `16px` | Tarjetas estándar |
| `--space-8` | `18px` | Secciones internas |
| `--space-9` | `20px` | Encabezados de tarjeta |
| `--space-10` | `22px` | Contenido de módulo |
| `--space-11` | `24px` | Encabezado general |
| `--space-12` | `28px` | Margen exterior de escritorio |

Reglas:

- Controles internos: `6px–12px`.
- Tarjetas: `14px–18px`.
- Separación entre bloques: `18px–24px`.
- Márgenes exteriores: `16px` en móvil y `28px` en escritorio.

---

## 6. Radios, bordes y profundidad

```css
:root {
  --radius-sm: 10px;
  --radius-md: 12px;
  --radius-lg: 14px;
  --radius-xl: 16px;
  --radius-pill: 999px;
}
```

### Bordes

- Tarjeta: `1px solid #DADADA`.
- Control: `1.5px solid #DADADA`.
- Selección: `#212121`.
- Marca o error: `#B86B84`.
- Advertencia: `#E0B94F`.

### Profundidad

- Tarjetas normales: sin sombra permanente.
- Selección: anillo suave generado con `#212121` y transparencia.
- Modal: sombra flotante generada con `#212121` y transparencia.
- No usar sombras decorativas pesadas.

---

## 7. Layout administrativo

### 7.1 Escritorio

```css
.app-shell {
  display: grid;
  grid-template-columns: 232px minmax(0, 1fr);
  min-height: 100vh;
}
```

- Sidebar: `232px`.
- Encabezado: padding horizontal de `28px`.
- Contenido: padding de `22px 28px 28px`.
- KPI: cuatro columnas.
- Tabla: scroll horizontal cuando sea necesario.

### 7.2 Escritorio reducido

Entre `761px` y `1120px`:

- Sidebar de `76px`.
- Mostrar iconos y ocultar etiquetas largas.
- KPI en dos columnas.
- Gráficas en una columna.

### 7.3 Móvil

Hasta `760px`:

- Navegación superior compacta en cuatro columnas.
- Contenido en una columna.
- Botones de acciones al ancho disponible.
- Filtros apilados.
- Modales con margen de `10px`.
- Tablas con desplazamiento horizontal.

---

## 8. Sidebar

- Fondo `#212121`.
- Texto principal `#EAEAEA`.
- Texto apagado y divisores `#DADADA`.
- Marca y contador `#FFDF7F` con texto `#212121`.
- Opción activa: mezcla de `#B86B84` y `#212121`.
- Radio de opción: `12px`.
- Altura mínima: `44px`.
- Tarjeta de usuario al final.

La navegación debe usar enlaces para destinos y botones para acciones que abren modales.

---

## 9. Encabezado y KPI

### Encabezado

- Etiqueta superior en `#B86B84`.
- Título entre `20px` y `24px`.
- Fecha o descripción en una mezcla visual de `#212121` y `#EAEAEA`.
- Acción principal con fondo `#FFDF7F` y borde `#E0B94F`.

### KPI

- Fondo `#EAEAEA`.
- Borde `#DADADA`.
- Radio `14px`.
- Padding `16px`.
- Icono de `42px`.
- Valor de `23px`, peso `800`.
- La tarjeta de advertencia puede usar fondo `#FFDF7F`.

---

## 10. Botones

```css
.btn {
  min-height: 40px;
  padding: 10px 15px;
  border-radius: 12px;
  font-weight: 700;
}
```

| Variante | Fondo | Texto | Borde |
|---|---:|---:|---:|
| Oscuro | `#212121` | `#EAEAEA` | `#212121` |
| Acento | `#FFDF7F` | `#212121` | `#E0B94F` |
| Delineado | `#EAEAEA` | `#212121` | `#DADADA` |
| Destructivo | `#B86B84` | `#EAEAEA` | `#B86B84` |

Estados:

- Hover: cambio de fondo o borde, sin modificar dimensiones.
- Active: desplazamiento vertical de `1px`.
- Focus: anillo de `3px` con `#E0B94F`.
- Disabled: opacidad reducida y cursor no permitido.

---

## 11. Formularios y filtros

- Altura mínima de `40px`.
- Fondo `#EAEAEA`.
- Borde `#DADADA`.
- Radio de `10px` a `14px`.
- Texto `#212121`.
- Foco con borde `#212121` y anillo suave.
- Label de `10px`, uppercase y peso `800`.
- No depender del placeholder como etiqueta.

Los filtros deben agrupar período, puesto y sucursal. En escritorio se presentan en fila; en móvil se apilan.

---

## 12. Tablas

- Encabezado con texto uppercase de `10px–11px`.
- Celdas de `12px–14px`.
- Divisor inferior `#DADADA`.
- Hover con mezcla suave de `#FFDF7F` y `#EAEAEA`.
- Selección con mezcla suave de `#B86B84` y `#EAEAEA`.
- Checkbox con acento `#B86B84`.
- Nombre del empleado en peso `700`.
- Mensajes vacíos centrados con altura suficiente.
- No utilizar estilos inline para estados.

---

## 13. Badges y estados

| Estado | Fondo | Texto |
|---|---:|---:|
| Activo/positivo | `#FFDF7F` | `#212121` |
| Advertencia | `#E0B94F` | `#212121` |
| Intermedio | `#FFDF7F` con borde `#E0B94F` | `#212121` |
| Error/severo | `#B86B84` | `#EAEAEA` |
| Neutral | `#DADADA` | `#212121` |

- Padding: `4px 8px`.
- Radio: pill.
- Tamaño: `10px–12px`.
- Peso: `700` u `800`.
- Incluir siempre una palabra que describa el estado.

---

## 14. Modales

- Overlay creado con `#212121` y transparencia.
- Superficie `#EAEAEA`.
- Ancho máximo normal: `700px`.
- Ancho máximo grande: `1180px`.
- Radio: `16px`.
- Encabezado fijo dentro del modal.
- Cierre circular de `40px`.
- Acciones alineadas a la derecha en escritorio y apiladas en móvil.
- Formularios en dos columnas; una columna en móvil.

Los modales deben declarar `role="dialog"`, `aria-modal="true"` y una relación `aria-labelledby`.

---

## 15. Gráficas y reportes

Chart.js y las exportaciones deben usar únicamente:

- Serie principal: `#B86B84`.
- Línea o texto fuerte: `#212121`.
- Serie de advertencia: `#E0B94F`.
- Serie positiva: `#FFDF7F`.
- Fondo neutral: `#DADADA`.
- Fondo de captura: `#EAEAEA`.

Ejemplo:

```js
const chartPalette = {
  ink: '#212121',
  page: '#EAEAEA',
  brand: '#B86B84',
  warning: '#E0B94F',
  line: '#DADADA',
  highlight: '#FFDF7F'
};
```

No usar colores predeterminados de librerías si quedan fuera de la paleta.

---

## 16. Accesibilidad

1. Mantener foco visible con `#E0B94F`.
2. Toda acción solo-icono debe incluir `aria-label` y `title` cuando ayude a explicar su función.
3. Los encabezados deben respetar una jerarquía lógica.
4. Los botones deben medir al menos `40px` de alto.
5. No usar color como único indicador.
6. Las tablas deben conservar encabezados semánticos.
7. Los formularios deben usar `label` real.
8. Los modales deben poder cerrarse con un control identificable.
9. Respetar `prefers-reduced-motion`.
10. Evitar texto menor de `10px`.

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    scroll-behavior: auto !important;
    transition-duration: 0.01ms !important;
    animation-duration: 0.01ms !important;
  }
}
```

---

## 17. Componentes reutilizables

El sistema debe centralizar, como mínimo:

1. `Button`: oscuro, acento, delineado y destructivo.
2. `Card`: normal, KPI, interactiva y seleccionada.
3. `Badge`: neutral, activo, advertencia y error.
4. `Input`/`Select`: normal, foco, error y disabled.
5. `SidebarItem`: normal, activo y contador.
6. `DataTable`: encabezado, fila, hover, selección y vacío.
7. `Modal`: normal y grande.
8. `Alert`: neutral, advertencia y error.
9. `Toast`: confirmación y error.
10. `ChartCard`: título y canvas.

No crear una clase diferente para cada pantalla si la estructura ya está cubierta por un componente base y una variante.

---

## 18. Tokens completos

```css
:root {
  /* Color */
  --color-ink: #212121;
  --color-page: #EAEAEA;
  --color-brand: #B86B84;
  --color-warning: #E0B94F;
  --color-line: #DADADA;
  --color-highlight: #FFDF7F;

  /* Typography */
  --font-sans: "Plus Jakarta Sans", system-ui, sans-serif;
  --font-mono: ui-monospace, Menlo, monospace;

  /* Spacing */
  --space-1: 4px;
  --space-2: 6px;
  --space-3: 8px;
  --space-4: 10px;
  --space-5: 12px;
  --space-6: 14px;
  --space-7: 16px;
  --space-8: 18px;
  --space-9: 20px;
  --space-10: 22px;
  --space-11: 24px;
  --space-12: 28px;

  /* Radius */
  --radius-sm: 10px;
  --radius-md: 12px;
  --radius-lg: 14px;
  --radius-xl: 16px;
  --radius-pill: 999px;

  /* Motion */
  --duration-fast: 150ms;
  --duration-normal: 250ms;
}
```

---

## 19. Ejemplos

### Botón principal

```html
<a class="btn btn-accent" href="../registrosweb/registrar.html">
  Registrar empleado
</a>
```

### KPI

```html
<article class="kpi-card kpi-card-warn">
  <span class="kpi-icon" aria-hidden="true">!</span>
  <div>
    <strong>3</strong>
    <span>Retrasos detectados</span>
  </div>
</article>
```

### Filtro

```html
<label class="filter-field">
  <span>Puesto</span>
  <select class="filter-select">
    <option>Todos los puestos</option>
  </select>
</label>
```

### Estado

```html
<span class="badge green">Activo</span>
<span class="retraso-badge severe">Severo</span>
```

---

## 20. Reglas de consistencia

1. No usar ningún color fuera de la paleta oficial.
2. No usar nombres CSS como `white`, `black`, `red`, `blue` o similares; usar tokens.
3. No añadir estilos inline nuevos.
4. No repetir hexadecimales fuera del bloque de tokens salvo integración inevitable en JavaScript.
5. Toda acción principal debe ser oscura o de acento.
6. Toda acción secundaria debe ser delineada.
7. Toda acción destructiva debe usar `#B86B84` y confirmación si es irreversible.
8. Toda tarjeta debe usar borde neutral.
9. Los totales y KPI deben destacar más que sus etiquetas.
10. Los estados deben incluir texto.
11. Mantener radios equivalentes para componentes equivalentes.
12. Validar escritorio, tablet y móvil antes de terminar un módulo.

---

## 21. Checklist de aceptación

### Paleta

- [ ] Solo aparecen los seis colores oficiales.
- [ ] Los colores de Chart.js respetan la paleta.
- [ ] Los fondos de PDF/captura respetan la paleta.
- [ ] No existen colores inline fuera de tokens.

### Tipografía

- [ ] `Plus Jakarta Sans` está aplicada.
- [ ] Títulos y KPI mantienen jerarquía.
- [ ] No hay texto menor de `10px`.

### Componentes

- [ ] Sidebar oscuro con estado activo.
- [ ] KPI con bordes y radios consistentes.
- [ ] Botones tienen hover, active y focus.
- [ ] Inputs y selects tienen etiquetas reales.
- [ ] Tablas permiten scroll horizontal.
- [ ] Modales son legibles y responsive.

### Accesibilidad

- [ ] Foco visible por teclado.
- [ ] Botones de icono tienen nombre accesible.
- [ ] Los estados no dependen solo del color.
- [ ] Se respeta movimiento reducido.
- [ ] Las áreas principales miden al menos `40px`.

### Validación técnica

- [ ] El JavaScript pasa validación de sintaxis.
- [ ] Todos los IDs esperados por JavaScript existen.
- [ ] Los endpoints siguen funcionando.
- [ ] Se revisó `git diff` antes de commit.

---

## 22. Resumen rápido

- Fondo y superficies: `#EAEAEA`.
- Texto y navegación: `#212121`.
- Marca y error: `#B86B84`.
- Advertencia y foco: `#E0B94F`.
- Bordes y divisores: `#DADADA`.
- Acción y estado positivo: `#FFDF7F`.
- Fuente: Plus Jakarta Sans.
- Sidebar: `232px`.
- Radios: `10px–16px`.
- Botón: altura mínima de `40px`.
- Tarjeta: borde neutral y sin sombra permanente.
- Responsive: sidebar compacto, filtros apilados y tablas con scroll.

Esta guía sustituye las referencias cromáticas anteriores. Cualquier módulo nuevo de TimeSnap debe partir de estos tokens y componentes.