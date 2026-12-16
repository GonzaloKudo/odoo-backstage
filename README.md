# BackStage Rent · Módulo de alquileres para Odoo

**Alumno/a:** *Gonzalo Muñoz García* · SGE · 2.º DAM · IES El Majuelo

## Apartado 0 · Mi instalación de Odoo

> Sustituye todo lo que está en *cursiva* y borra las líneas que empiezan por `>`. Escribe con tus palabras.

### 1. Mi equipo, el sistema operativo y la base de datos

| | |
|---|---|
| Sistema operativo de mi equipo | *Debian GNU/Linux 13* |
| Sistema operativo dentro del contenedor de Odoo | *Ubuntu 24.04.5 LTS* |
| Gestor de base de datos y versión | *psql (PostgreSQL) 16.16 (Debian 16.16-1.pgdg13+1)* |
| Versión de Odoo y puerto | *imagen: odoo:19.0, Puerto: 8070:8069)* |

*En una o dos frases: por qué usamos Docker en lugar de instalar Odoo directamente en el ordenador.*
Porque al estar en un contenedor evitando fallos de compatibilidad ya que el contenedor contiene todo lo necesario y herramientas como librerias para su ejecucion permitiendo que sea multiplataforma.
### 2. Arquitectura

> Completa el esquema con los datos de tu `docker-compose.yml`.

```text
Navegador ──puerto localhost:8069──▶ contenedor imagen odoo:19.0 · servidor ──▶ contenedor imagen postgres:16
                                   │                          │
                            volumen ./addons            volumen odoo_web_data
```

*-El navegador habla con el contenedor odoo para vincular la base de datos guardandolos fuera de los contenedores.
-El servidor de apliaciones es el contenedor que contiene todo lo necesario para la ejecución de odoo.
-La capa de datos es donde esta la base de datos de odoo con todos los equipos, etc*

### 3. Comprobación y copia de seguridad

![docker compose ps](docs/ps.png)

*Aqui se muestran todos los contenedores ejecutados, en mi caso hay 2, la base de datos y el odoo*

*Copia de seguridad: nombre y tamaño del `.zip` que has descargado y dónde lo guardas (fuera del repositorio).

*nombre: backstage_2026-11-25_14-50-48.zip, tamaño: 4,7 MB
ubicacion: /home/alumno/Documentos/GonzaloMuñoz


### 4. Licencia

*la primera diferencia y más clara es que Odoo comunity es de código abierto permitiendo su modificación de forma gratuita y la enterprise es cerrada teniendo que pagar una subscripción para su uso, el comunity tiene opciones muy básicas pero es modificable y el enterprice tiene un monton de opciones adicionales expandiendo su uso considerablemente como control de calidad y opciones con inteligencia artificial, la linencia LGPL-3 permite su modificación, uso y comercialización gratuita.
*

### 5. Incidencias

| Issue | Problema | Causa | Solución |
|---|---|---|---|
| *[#1](enlace a la issue)* | | | |

## Apartado 1 · Mi módulo `backstage_rent`

> Pega esto debajo del Apartado 0 en tu `README.md`. Sustituye lo que está en *cursiva* y borra las líneas que empiezan por `>`. Escribe con tus palabras.

### 1. Modelos y campos

#### `backstage.equipo`

| Campo | Tipo | Para qué sirve |
|---|---|---|
| `name` | `Char` | *Asigna un nombre al equipo* |
| `categoria` | `selection` | *Selecciona el tipo del objeto ya sea sonido, luz, camara, etc* |
| `precio_dia` | `Float` | *Indica el precio del producto por día* |
| `estado` | `selection` | *Indica si el objeto esta alquilado, disponible o en el taller* |
| `imagen` | `Image` | *Le asigna una imagen al producto* |
| `alquiler_ids` | `One2many` | *Aqui estan los id de los alquileres para un solo equipo* |
| `fecha_compra` | `Date` |*Indica la fecha de la compra* |
| `notas` | `Text` | *Asigna un apartado donde puedes poner una breve nota, como una descripción del producto* |
| `active` | `Boolean` | *Indica si el producto esta visible o no* |
| *(los demás campos que tengas)* | | |

#### `backstage.alquiler`

| Campo | Tipo | Para qué sirve |
|---|---|---|
| `equipo_id` | `Many2one` | *para cada equipo puede haber muchos alquileres, aqui va el id del equipo* |
| `cliente_id` | `Many2one` | *para cada cliente puede haber muchos alquileres, aqui va el id del cliente* |
| `fecha_inicio` y `fecha_fin` | `Date` | *La fecha de inicio y fin del alquiler* |
| `estado` | `Selection` | *El estado del alquiler, si esta devuelto, en curso o en presupuesto* |
| `dias` y `total` | `Integer` | `Float` | *Indica el numero de dias del alquiler y el precio total de este|

### 2. Cómo se calcula el total
*Dos o tres frases: qué hace `_compute_total`, para qué sirve `@api.depends` y cuándo se vuelve a calcular.*

_compute_total: calcula los días del alquiler restando la fecha de fin menos la de inicio y sumando 1 para contar también el primer día

@api.depends le dice a Odoo que campos depende el calculo como la fecha de inicio provocando que el calculo se vuelva a calcular solo cada vez que se cambia una fecha o el precio de un equipo


```python
@api.depends('fecha_inicio', 'fecha_fin', 'equipo_id.precio_dia')
def _compute_total(self):
    for alquiler in self:
        if alquiler.fecha_inicio and alquiler.fecha_fin:
            alquiler.dias = (alquiler.fecha_fin - alquiler.fecha_inicio).days + 1
        else:
            alquiler.dias = 0
        alquiler.total = alquiler.dias * alquiler.equipo_id.precio_dia
```

### 3. Consultas con `odoo shell`

```python
# tus tres consultas, cada una con su resultado debajo como comentario

Equipos de iluminacion o de sonido: equipos.search([('categoria', 'in', ['luz', 'sonido'])]).mapped('name')
# ['Panel LED Aputure', 'Kit micros Rode']

Clientes que han alquilado alguna camara: alquileres.search([('equipo_id.categoria', '=', 'camara')]).mapped('cliente_id.name')
# ['Bodas Luz de Sur', 'streamer@pixelqueen']

Alquileres retrasados: alquileres.search([('estado', '=', 'en_curso'), ('fecha_fin', '<', odoo.fields.Date.today())]).mapped('equipo_id.name')
# ['Canon R6']
```

### 4. Capturas

![Catálogo de equipos](docs/catalogo.png)

![Formulario de un alquiler con su total](docs/alquiler.png)

## Apartado 2 · Las vistas y el contrato

### 1. Mis vistas

#### `alquiler_views.xml`

| Lista | Formulario | Tarjetas | Búsqueda | Calendario | Gráfico | Pivote |
|---|---|---|---|---|---|---|
|`backstage.alquiler.list`|`backstage.alquiler.form`|`backstage.alquiler.kanban`|`backstage.alquiler.search`|---|---|---|





