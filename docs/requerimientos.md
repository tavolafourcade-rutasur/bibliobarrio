# Requerimientos — BiblioBarrio (BIB)

## Casuística

La biblioteca comunitaria del barrio presta unos 600 libros a 180 socios. Hoy todo se anota en un
cuaderno: quién se llevó qué libro y cuándo debe devolverlo. Dos voluntarias atienden por turnos y
reciben a diario la misma pregunta por WhatsApp: «¿está disponible tal libro?». Para responder
tienen que ir al estante o revisar el cuaderno. Cuando el cuaderno se equivoca, un libro prestado
figura como libre, el socio viaja en vano y los vencidos se descubren semanas tarde.

BiblioBarrio es una API que guarda el estado de cada libro y registra préstamos y devoluciones,
para que el socio consulte solo y las voluntarias dejen el cuaderno.

## Acta de requerimientos (reunión con la coordinadora de la biblioteca)

Datos de ejemplo, inventados para este proyecto. No hay datos reales de personas.

| ID | Lo que pidió | Quién |
|---|---|---|
| RF-01 | «Que el socio pueda ver si un libro está disponible con el código que va en el lomo, sin escribirnos.» | Coordinadora |
| RF-02 | «Si alguien escribe un código que no existe o lo escribe mal, que le diga qué hacer, no una pantalla de error.» | Coordinadora |
| RF-03 | «Cuando presto un libro, lo marco en el sistema y queda la fecha de devolución. Un libro ya prestado no se puede prestar otra vez.» | Voluntaria de turno |
| RF-04 | «Cuando lo devuelven, lo marco y vuelve a figurar disponible.» | Voluntaria de turno |
| RF-05 | «Muchos no saben el código: que puedan buscar por título.» | Coordinadora |
| RF-06 | «Al abrir quiero la lista de préstamos vencidos para llamar a esos socios.» | Coordinadora |
| RF-07 | «Nadie debería tener más de 3 libros a la vez.» | Coordinadora |
| RF-08 | «Que se pueda renovar un préstamo una vez, por dos semanas más.» | Voluntaria de turno |
| RF-09 | «Si el libro está prestado, que el socio pueda reservarlo para cuando vuelva.» | Coordinadora |
| RF-10 | «Registrar a un socio nuevo sin llenar la ficha de papel.» | Voluntaria de turno |

## Reglas de negocio

- Un libro está en uno de dos estados: `disponible` o `prestado`.
- El código de un libro tiene 3 letras del género, un guion y 4 números: `NOV-0142`, `INF-0031`.
- Un préstamo dura 14 días. Un libro prestado no se presta de nuevo hasta que se devuelve.
- Un socio se identifica por su número de socio (`S-014`). No se guardan nombres ni teléfonos.

## Acordado para el primer sprint

Lo más urgente es dejar de responder a mano: consultar un libro por su código, con mensajes claros
cuando el código no existe o está mal escrito, y registrar el préstamo desde el sistema.

## De requisito a historia

| Requisito | Historia en Jira |
|---|---|
| RF-01 | BIB-4 Consultar la disponibilidad de un libro por su código |
| RF-02 | BIB-5 Ver un mensaje claro cuando el código no existe o está mal escrito |
| RF-03 | BIB-6 Registrar el préstamo de un libro disponible |
| RF-04 | BIB-7 Registrar la devolución de un libro |
| RF-05 | BIB-8 Buscar libros por título |
| RF-06 | BIB-9 Ver los préstamos vencidos al inicio del día |
| RF-07 | BIB-10 Limitar a 3 los préstamos activos por socio |
| RF-08 | BIB-11 Renovar un préstamo una sola vez |
| RF-09 | BIB-12 Reservar un libro que está prestado |
| RF-10 | BIB-13 Registrar a un socio nuevo |
