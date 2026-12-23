# Atlas de ciberseguridad

Qué incidentes hubo entre septiembre y diciembre de 2026, quién los reconoce y qué falta por saber. De Canarias al mundo.

**Verlo:** https://josuebh.github.io/Proyectos/Mundial/atlas-ciberseguridad/
**Solo Canarias:** https://josuebh.github.io/Proyectos/Mundial/atlas-ciberseguridad/#zona=Canarias

## Cómo leerlo

- **Es una selección documental, no un censo.** Un territorio con más fichas no es más vulnerable: puede ser el que más se ha mirado.
- **Cada ficha enlaza su fuente** y dice quién la firma: la entidad, una autoridad, un equipo técnico, la prensa o un agregador.
- **Lo no confirmado va aparte.** Lo que publican los grupos de extorsión no cuenta como incidente, y no se nombra a las entidades señaladas salvo que ya lo hiciera la prensa.
- **Las cifras no se suman.** Personas, registros, tarjetas y correos miden cosas distintas.

## Cómo está hecho

Los datos viven en un libro de Excel, con una fila por hito y sus fuentes. Un programa en Python lo revisa, rechaza lo que no cuadra y escribe esta página: un solo fichero, sin cookies ni llamadas a otros servicios. Si el navegador no ejecuta JavaScript, la misma página enseña una versión de lectura.

El libro no está aquí porque guarda notas de trabajo y enlaces que señalan a empresas sin confirmar. Desde la página sí se pueden descargar las fichas publicadas en CSV y JSON.

`comprobar.py` revisa en cada subida que la página no se ha tocado a mano y que no lleva nada que deba quedarse fuera.

## Límites

La edición 23D-R3 se cerró el 23 de diciembre de 2026 y no se actualiza sola. Algunos casos seguían abiertos ese día. Si ves un error, [avísame](https://www.linkedin.com/in/josuebh) y lo corrijo.

Autor: Josué Bermejo Hernández. Edita: Digital Canarias.
Cartografía de Natural Earth, dominio público. Tipografía Poppins, con licencia SIL OFL 1.1 (`OFL.txt`).
