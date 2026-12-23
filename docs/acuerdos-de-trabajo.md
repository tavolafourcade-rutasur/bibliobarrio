# Acuerdos de trabajo — BiblioBarrio (BIB)

## 1. Workflow del tablero

| Estado | Qué significa | Quién mueve la tarjeta y cuándo |
|---|---|---|
| Por hacer | La historia está estimada y tiene criterios de aceptación, pero nadie la empezó. | Entra aquí al planificar el sprint. |
| En curso | Alguien la está construyendo en su rama. | Quien la toma, al crear la rama. Jira la asigna a esa persona. |
| Listo | Su pull request está fusionado en `main` con aprobación y con el check `tests` en verde. | El flujo `BIB – PR fusionado → Done`, al fusionar el pull request. Si el flujo no la mueve, la mueve el autor y anota la causa (ver sección 5). |

Automatizaciones activas:

- `BIB – Bug entra priorizado`: cuando se crea un Error, le pone prioridad High.
- `BIB – Tomar historia`: cuando una Historia pasa a En curso, la asigna a quien la movió y comenta la rama sugerida (`BIB-<n>-descripcion-corta`).
- `BIB – PR fusionado → Done`: cuando se fusiona un pull request y a la actividad no le quedan pull requests abiertos, la pasa a Listo y registra `Fusionado: BIB-<n>`.

## 2. Definition of Done

Una historia está en Listo solo cuando:

- [ ] Cada escenario de sus criterios de aceptación tiene al menos un test que lo cubre.
- [ ] El check `tests` del workflow CI está en verde en su pull request.
- [ ] El pull request tiene la clave en el título y la aprobación de un colaborador distinto del autor.
- [ ] El pull request está fusionado en `main`.
- [ ] El README lista la función en "Funciones disponibles".
- [ ] El panel Desarrollo de la historia en Jira muestra su rama, sus commits, su pull request y su build.

Qué parte la comprueba GitHub o Jira por mí: la protección de `main` impide fusionar sin una aprobación y sin el check `tests` en verde; el flujo `BIB – PR fusionado → Done` está hecho para pasar la historia a Listo (en el Sprint 1 se disparó, pero no llegó a moverla; ver sección 5). A mano quedan dos puntos: que cada escenario tenga su test y que el README esté al día. Los revisa quien aprueba el pull request.

Si una historia no cumple la DoD: no se fusiona y no cuenta en la velocity. Al cerrar el sprint vuelve al backlog y se vuelve a planificar.

## 3. Convenciones de nombres

- Rama: `BIB-<n>-<descripcion-corta>` · Commit: `BIB-<n> <Verbo en presente> <qué cambia>` · Título del PR: `BIB-<n> <título del elemento en Jira>`
- La clave va siempre en mayúsculas. Es lo que usa Jira para enlazar la rama, los commits y el pull request con la actividad.
- Smart commits: solo `#comment`, al final del mensaje y en la misma línea que la clave. Se usó en `BIB-6 Registra el préstamo y rechaza un libro ya prestado #comment ...`. Al revisar BIB-6 el 22-dic-2026, Jira no mostraba ese comentario; la causa probable es que el correo del commit no coincide con el de la cuenta de Atlassian. No se usan `#done` ni otras transiciones: de eso se encarga el flujo.

## 4. Backlog

- Quién lo mantiene y lo prioriza: el dueño del proyecto. Las historias se ordenan por el valor para la biblioteca: primero lo que evita consultas por WhatsApp y el uso del cuaderno.
- Cómo se escribe una historia: "Como <rol>, quiero <acción>, para <beneficio>", con criterios de aceptación en escenarios Dado / Cuando / Entonces. Cada historia nace de un requisito de `docs/requerimientos.md`.
- Qué se estima y con qué escala: solo las historias, en story points con la escala 1, 2, 3, 5, 8. Una historia de 8 se parte en dos. Los errores y las tareas técnicas no se estiman.

## 5. Lectura de las métricas del Sprint 1

Sprint 1: 22-dic-2026, con 3 historias (BIB-4, BIB-5 y BIB-6).

- Velocity: compromiso 7 puntos, completado 7 puntos.
- Burndown: plana en 7 puntos desde el inicio (12:26) y caída al final en dos escalones seguidos: a las 15:39 de 7 a 3 (BIB-4 y BIB-5) y minutos después a 0 (BIB-6). No bajó de a poco: todo se cerró cuando llegaron las aprobaciones.
- Cycle time (En curso → Listo, del Control Chart): BIB-4 3 h 7 min, BIB-5 2 h 35 min, BIB-6 16 min. Promedio de los 4 elementos terminados (incluye la tarea BIB-15): 2 h 5 min.
- Lead time (Por hacer + En curso, del Control Chart): promedio 3 h 44 min, mínimo 3 h 15 min, máximo 4 h 7 min. BIB-6: 4 h 7 min; BIB-4 y BIB-5: cerca de 3 h 47 min cada una (valor aproximado, sacado del promedio y la mediana del gráfico).
- Qué dicen: se completó lo comprometido. En BIB-4 y BIB-5 casi todo el tiempo en curso fue espera de la revisión de un compañero, no trabajo. BIB-6 pasó casi 4 horas en Por hacer y 16 minutos en curso, porque no podía empezar hasta que el CI y la protección de `main` estuvieran fusionados.
- El flujo `BIB – PR fusionado → Done` se disparó en cada merge, pero no movió ninguna tarjeta: la condición JQL `development[pullrequests].open = 0` se evaluó antes de que Jira registrara el pull request como fusionado (Audit log). BIB-4, BIB-5, BIB-6 y BIB-15 se pasaron a Listo a mano.
- Conclusión accionable para el Sprint 2:
  1. Comprometer 7 puntos, no más, hasta tener un segundo dato de velocity.
  2. Pedir la revisión en el chat apenas el check `tests` esté en verde y tener dos colaboradores confirmados antes de iniciar el sprint.
  3. Una rama por historia, creada desde `main` al día; no apilar ramas, para que cada historia tenga un solo pull request.
  4. Ajustar el flujo `BIB – PR fusionado → Done` para que vuelva a leer los datos de la actividad antes de la condición JQL, y probarlo con la primera historia.
- Límite de esta lectura: es un solo sprint, de pocas horas, con una sola persona. La velocity tiene un único punto y los promedios del Control Chart salen de 4 elementos, así que no muestran tendencia. Los tiempos miden sobre todo la espera de aprobaciones. Sirven para empezar a medir, no para comparar con otros proyectos.
