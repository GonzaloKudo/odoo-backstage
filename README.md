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
