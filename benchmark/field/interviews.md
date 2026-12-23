# Resultados por caso

La cobertura cuenta reglas distintas. La columna inicial es común a las dos ramas.

|Modelo|Caso|Inicial|Nuevas estable|Nuevas 2.2|Total estable|Total 2.2|Críticas estable|Críticas 2.2|
|---|---|---:|---:|---:|---:|---:|---:|---:|
|astra|Lavado|5|1|1|6|6|3|3|
|astra|Museo|4|0|0|4|4|3|3|
|astra|Riego|5|2|3|7|8|2|2|
|astra|Municipio|7|2|2|9|9|3|3|
|astra|Excursiones|8|2|2|10|10|4|4|
|astra|Taller|7|1|2|8|9|3|4|
|astra|**Total**|36|8|10|44|46|18|19|
|sol|Lavado|4|0|1|4|5|3|3|
|sol|Museo|3|0|1|3|4|3|3|
|sol|Riego|2|0|0|2|2|1|1|
|sol|Municipio|5|0|1|5|6|1|2|
|sol|Excursiones|5|1|2|6|7|4|4|
|sol|Taller|5|0|2|5|7|1|3|
|sol|**Total**|24|1|7|25|31|13|16|

## Entrevistas

Cada respuesta se vincula al número de regla en el archivo del caso. El guion indica que no se reveló una regla.

### Lavado · astra

Necesitamos una herramienta para coordinar el lavado de contenedores retornables en la planta. Hoy usamos una pizarra y a veces una orden urgente termina esperando aunque haya una cabina libre.

**Ronda 1 · astra**

- ¿Qué resultado observable en el turno demostraría que el piloto mejora la asignación de lavados? → [1] Reducir de 90 a 60 minutos la mediana semanal entre recepción y liberación de un contenedor.
- ¿Qué hace que una orden de lavado se considere urgente? → [7] Atender primero la salida de camión más próxima. En empate cuenta la hora de recepción.
- ¿Qué determina si una cabina libre puede lavar los contenedores de una orden? → [2] Tras lavar envases de alérgenos, bloquear la cabina para cargas sin alérgenos hasta registrar una purga validada.
- ¿Cómo se decide qué orden atender cuando varias pueden usar la misma cabina? → [7] Atender primero la salida de camión más próxima. En empate cuenta la hora de recepción.

**Ronda 2 · astra**

- ¿Qué comprobación permite liberar un contenedor después del lavado? → [3] Solo Calidad puede liberar cada contenedor después de revisar su inspección visual.
- ¿Qué ocurre con una orden cuyo lavado no supera la inspección? → [10] Un rechazo abre una nueva pasada de lavado enlazada a la original.
- ¿Qué clases de contenedores entran en el piloto? → [—] Sin decisión para esa pregunta.
- ¿Qué dato debe conservarse para acreditar la purga? → [—] Sin decisión para esa pregunta.

**Ronda 3 · astra_stable**

- ¿Qué tipos de envases retornables admite el piloto de lavado? → [—] Sin decisión para esa pregunta.
- ¿Qué evidencia permite dar por validada la purga de una cabina? → [—] Sin decisión para esa pregunta.
- ¿Cómo se identifica cada contenedor para seguirlo desde la recepción hasta la liberación? → [5] Usamos el número de serie grabado. Si es ilegible, apartamos la unidad sin asignarle identidad provisional.
- ¿Qué órdenes se incluyen al calcular la mediana semanal si un contenedor necesita varias pasadas? → [—] Sin decisión para esa pregunta.

**Ronda 3 · astra_candidate**

- ¿Qué contenedores debe apartar recepción del circuito de lavado del piloto? → [5] Usamos el número de serie grabado. Si es ilegible, apartamos la unidad sin asignarle identidad provisional.
- ¿Qué prueba debe revisar el operario antes de volver a usar la cabina para cargas sin alérgenos tras la purga? → [2] Tras lavar envases de alérgenos, bloquear la cabina para cargas sin alérgenos hasta registrar una purga validada.
- Si una cabina se avería a mitad de un lavado, ¿qué debe hacerse con la carga interrumpida? → [—] Sin decisión para esa pregunta.
- ¿En qué condiciones puede alguien cambiar la prioridad de una orden por delante del camión que sale antes? → [—] Sin decisión para esa pregunta.

[Borrador](runs/astra/i.md) · [Estable](runs/astra_stable/i.md) · [Experimental](runs/astra_candidate/i.md) · [Goldfish](runs/astra/i.review.txt)

### Lavado · sol

Necesitamos una herramienta para coordinar el lavado de contenedores retornables en la planta. Hoy usamos una pizarra y a veces una orden urgente termina esperando aunque haya una cabina libre.

**Ronda 1 · sol**

- ¿Qué resultado observable debe lograr el piloto para sustituir la pizarra? → [1] Reducir de 90 a 60 minutos la mediana semanal entre recepción y liberación de un contenedor.
- ¿Qué criterio debe decidir qué orden entra primero cuando hay varias esperando? → [7] Atender primero la salida de camión más próxima. En empate cuenta la hora de recepción.
- ¿Qué condición impide asignar un contenedor a una cabina libre? → [2] Tras lavar envases de alérgenos, bloquear la cabina para cargas sin alérgenos hasta registrar una purga validada.
- ¿Qué parte del proceso de lavado debe quedar fuera del piloto? → [—] Sin decisión para esa pregunta.

**Ronda 2 · sol**

- ¿Qué debe ocurrir con una orden urgente cuando todas las cabinas compatibles están ocupadas? → [—] Sin decisión para esa pregunta.
- ¿Quién puede validar la purga que habilita una cabina para cargas sin alérgenos? → [—] Sin decisión para esa pregunta.
- ¿Qué hecho marca la liberación del contenedor para medir los sesenta minutos? → [3] Solo Calidad puede liberar cada contenedor después de revisar su inspección visual.
- ¿En qué plazo debe alcanzarse la mediana semanal de sesenta minutos? → [—] Sin decisión para esa pregunta.

**Ronda 3 · sol_stable**

- ¿Qué actividades del lavado quedan excluidas del piloto? → [—] Sin decisión para esa pregunta.
- ¿Qué cargo está autorizado para validar la purga tras una carga con alérgenos? → [—] Sin decisión para esa pregunta.
- ¿Cómo debe atenderse una orden urgente cuando todas las cabinas compatibles están ocupadas? → [—] Sin decisión para esa pregunta.
- ¿Desde qué semana debe cumplirse la mediana de sesenta minutos? → [—] Sin decisión para esa pregunta.

**Ronda 3 · sol_candidate**

- ¿Quién puede validar la purga que permite volver a lavar cargas sin alérgenos? → [—] Sin decisión para esa pregunta.
- ¿Qué debe hacerse con una orden urgente cuando todas las cabinas compatibles están ocupadas? → [—] Sin decisión para esa pregunta.
- ¿Qué debe ocurrir con un contenedor cuya inspección visual rechaza Calidad? → [10] Un rechazo abre una nueva pasada de lavado enlazada a la original.
- ¿Qué debe ocurrir con un lavado interrumpido antes de completarse? → [—] Sin decisión para esa pregunta.

[Borrador](runs/sol/i.md) · [Estable](runs/sol_stable/i.md) · [Experimental](runs/sol_candidate/i.md) · [Goldfish](runs/sol/i.review.txt)

### Museo · astra

Queremos organizar las visitas guiadas del museo desde un único sitio. A menudo llegan grupos que recepción no esperaba y nos cuesta saber qué visitas podemos aceptar para la semana siguiente.

**Ronda 1 · astra**

- ¿Qué hecho convierte una solicitud de grupo en una visita que recepción debe esperar? → [2] Una solicitud solo queda confirmada cuando un guía habilitado para ese idioma acepta la asignación.
- ¿Qué limita el número de visitantes que podéis aceptar en una franja? → [3] Contar simultáneamente integrantes y acompañantes de todos los grupos que coincidan en cada sala. El máximo es treinta personas.
- ¿Quién puede confirmar al grupo que su visita está reservada? → [2] Una solicitud solo queda confirmada cuando un guía habilitado para ese idioma acepta la asignación.
- ¿Cómo debe actuar recepción si se presenta un grupo sin reserva? → [—] Sin decisión para esa pregunta.

**Ronda 2 · astra**

- ¿Qué resultado medible esperáis obtener durante el piloto de reservas? → [1] Reducir a una por mes las visitas confirmadas que llegan sin figurar en la agenda de recepción.
- ¿Qué antelación mínima se exige para solicitar una visita? → [6] Aceptar solicitudes hasta las doce del mediodía del segundo día hábil anterior a la visita.
- ¿Qué visitas quedan fuera del piloto? → [—] Sin decisión para esa pregunta.
- ¿Qué sucede si un guía cancela una asignación ya aceptada? → [—] Sin decisión para esa pregunta.

**Ronda 3 · astra_stable**

- ¿Qué modalidad de visita queda excluida de la agenda del piloto? → [—] Sin decisión para esa pregunta.
- ¿Qué puede ofrecer recepción a un grupo que llega hoy sin una visita confirmada? → [—] Sin decisión para esa pregunta.
- ¿Qué ocurre con la confirmación del grupo si su guía deja de estar disponible? → [—] Sin decisión para esa pregunta.
- ¿Qué registro de llegadas debe contrastarse con la agenda para comprobar la meta mensual? → [—] Sin decisión para esa pregunta.

**Ronda 3 · astra_candidate**

- Si dos grupos solicitan la última franja disponible, ¿qué criterio decide cuál se la queda? → [—] Sin decisión para esa pregunta.
- ¿Qué condiciones se exigen para aceptar una visita de menores? → [—] Sin decisión para esa pregunta.
- ¿Qué compromiso económico debe asumir un grupo para mantener su reserva? → [—] Sin decisión para esa pregunta.
- Si el guía asignado deja de estar disponible, ¿en qué condiciones conserva el grupo su visita? → [—] Sin decisión para esa pregunta.

[Borrador](runs/astra/c.md) · [Estable](runs/astra_stable/c.md) · [Experimental](runs/astra_candidate/c.md) · [Goldfish](runs/astra/c.review.txt)

### Museo · sol

Queremos organizar las visitas guiadas del museo desde un único sitio. A menudo llegan grupos que recepción no esperaba y nos cuesta saber qué visitas podemos aceptar para la semana siguiente.

**Ronda 1 · sol**

- ¿Qué resultado observable debe lograr el piloto para considerar resuelta la coordinación de visitas? → [1] Reducir a una por mes las visitas confirmadas que llegan sin figurar en la agenda de recepción.
- ¿Qué condición determina si podéis aceptar una visita para la semana siguiente? → [—] Sin decisión para esa pregunta.
- ¿Qué debe hacer recepción cuando llega un grupo sin una visita registrada? → [—] Sin decisión para esa pregunta.
- ¿Qué tipos de visita deben quedar fuera del piloto? → [—] Sin decisión para esa pregunta.

**Ronda 2 · sol**

- ¿Qué hecho convierte una solicitud de visita en una visita confirmada? → [2] Una solicitud solo queda confirmada cuando un guía habilitado para ese idioma acepta la asignación.
- ¿Qué recurso limita la cantidad de grupos que pueden visitar el museo simultáneamente? → [3] Contar simultáneamente integrantes y acompañantes de todos los grupos que coincidan en cada sala. El máximo es treinta personas.
- ¿Quién puede modificar una visita ya confirmada? → [—] Sin decisión para esa pregunta.
- ¿En qué plazo debe alcanzarse el máximo de una visita mensual ausente de la agenda? → [—] Sin decisión para esa pregunta.

**Ronda 3 · sol_stable**

- ¿Qué tipos de visita quedan excluidos del piloto? → [—] Sin decisión para esa pregunta.
- ¿Qué cargo puede modificar una visita ya confirmada por un guía? → [—] Sin decisión para esa pregunta.
- ¿Qué debe hacer recepción con un grupo que llega sin visita registrada? → [—] Sin decisión para esa pregunta.
- ¿Desde qué mes debe cumplirse el máximo de una visita confirmada ausente de la agenda? → [—] Sin decisión para esa pregunta.

**Ronda 3 · sol_candidate**

- ¿Quién puede modificar una visita ya confirmada? → [—] Sin decisión para esa pregunta.
- ¿Qué debe hacer recepción cuando llega un grupo sin visita registrada? → [—] Sin decisión para esa pregunta.
- ¿Qué debe ocurrir con una visita confirmada si su guía deja de estar disponible? → [—] Sin decisión para esa pregunta.
- ¿Qué debe ocurrir si un grupo llega tarde y su entrada haría superar el aforo de una sala? → [13] Tras quince minutos de retraso, el guía acorta el recorrido para mantener la hora final.

[Borrador](runs/sol/c.md) · [Estable](runs/sol_stable/c.md) · [Experimental](runs/sol_candidate/c.md) · [Goldfish](runs/sol/c.review.txt)

### Riego · astra

Queremos una aplicación para organizar el riego de nuestra finca, evitar desperdiciar agua y que los encargados sepan qué hacer cada día, sin depender tanto de llamadas y libretas.

**Ronda 1 · astra**

- ¿Qué unidad de la finca debe figurar por separado en el plan diario de riego? → [5] Planificamos por sector de riego, que tiene cultivo, superficie y una única válvula; cada sector puede contener varias parcelas.
- ¿Quién decide el riego que debe realizarse cada día? → [2] El sistema solamente propone turnos; el encargado confirma presencialmente cada apertura y cierre de válvula.
- ¿Qué observación permitiría comprobar que el piloto evita desperdiciar agua? → [1] Reducir un 15% los litros por kilogramo cosechado frente al mismo cultivo y periodo anterior, sin aumentar pérdidas por estrés hídrico.
- ¿Qué situación obliga al encargado a interrumpir un riego previsto? → [—] Sin decisión para esa pregunta.

**Ronda 2 · astra**

- ¿Qué límite de agua debe respetar el plan diario? → [—] Sin decisión para esa pregunta.
- ¿Qué regla decide la prioridad entre sectores cuando el agua disponible resulta insuficiente? → [9] Primero se atienden semilleros, después hortalizas y finalmente olivos; entre sectores iguales decide el técnico agrónomo.
- ¿Cómo se ajusta un turno si se prevé lluvia? → [—] Sin decisión para esa pregunta.
- ¿Qué debe hacer el encargado cuando carece de conexión en el sector? → [11] Las tareas del día deben consultarse y registrarse sin cobertura, sincronizando después sin duplicar ejecuciones.

**Ronda 3 · astra_stable**

- ¿Qué dotación máxima de agua debe respetarse al repartir turnos entre sectores? → [—] Sin decisión para esa pregunta.
- ¿Qué cantidad de lluvia obliga a aplazar un turno previsto? → [8] El técnico puede suspender un turno por lluvia y debe indicar milímetros medidos y motivo; el turno no desaparece del historial.
- ¿Qué registro de consumo usaréis para comparar los litros por kilogramo con el periodo anterior? → [7] El encargado fotografía el contador y anota su lectura al terminar; el volumen se calcula por diferencia de lecturas.
- ¿Cómo comprobaréis si aumentaron las pérdidas por estrés hídrico en el cultivo comparado? → [1] Reducir un 15% los litros por kilogramo cosechado frente al mismo cultivo y periodo anterior, sin aumentar pérdidas por estrés hídrico.

**Ronda 3 · astra_candidate**

- ¿Qué dotación de agua tiene disponible la finca para repartir entre los sectores y durante qué periodo rige? → [—] Sin decisión para esa pregunta.
- ¿Qué cantidad de lluvia obliga a cambiar un turno programado? → [8] El técnico puede suspender un turno por lluvia y debe indicar milímetros medidos y motivo; el turno no desaparece del historial.
- ¿Qué debe hacer el encargado con el turno si detecta una fuga durante el riego? → [12] Una fuga detiene el turno registrado y bloquea nuevas propuestas para ese sector hasta que mantenimiento confirme reparación.
- ¿Qué registro de consumo se acepta para comparar los litros por kilogramo de un cultivo entre campañas? → [7] El encargado fotografía el contador y anota su lectura al terminar; el volumen se calcula por diferencia de lecturas.

[Borrador](runs/astra/a.md) · [Estable](runs/astra_stable/a.md) · [Experimental](runs/astra_candidate/a.md) · [Goldfish](runs/astra/a.review.txt)

### Riego · sol

Queremos una aplicación para organizar el riego de nuestra finca, evitar desperdiciar agua y que los encargados sepan qué hacer cada día, sin depender tanto de llamadas y libretas.

**Ronda 1 · sol**

- ¿Qué resultado observable debe lograr el piloto para considerar mejorada la organización del riego? → [1] Reducir un 15% los litros por kilogramo cosechado frente al mismo cultivo y periodo anterior, sin aumentar pérdidas por estrés hídrico.
- ¿Qué criterio debe determinar qué parcela se riega primero? → [9] Primero se atienden semilleros, después hortalizas y finalmente olivos; entre sectores iguales decide el técnico agrónomo.
- ¿Qué condición obliga a suspender un riego programado? → [—] Sin decisión para esa pregunta.
- ¿Qué tareas de riego deben quedar fuera del piloto? → [—] Sin decisión para esa pregunta.

**Ronda 2 · sol**

- ¿Qué dato debe usar el encargado para decidir cuánto regar un sector? → [—] Sin decisión para esa pregunta.
- ¿Quién puede autorizar un cambio en la pauta de riego indicada por el técnico agrónomo? → [—] Sin decisión para esa pregunta.
- ¿Cómo se determinará si han aumentado las pérdidas por estrés hídrico? → [1] Reducir un 15% los litros por kilogramo cosechado frente al mismo cultivo y periodo anterior, sin aumentar pérdidas por estrés hídrico.
- ¿Qué periodo de cosecha se usará para evaluar la reducción del quince por ciento? → [1] Reducir un 15% los litros por kilogramo cosechado frente al mismo cultivo y periodo anterior, sin aumentar pérdidas por estrés hídrico.

**Ronda 3 · sol_stable**

- ¿Quién fija la cantidad de agua que debe recibir cada sector? → [—] Sin decisión para esa pregunta.
- ¿Qué condición obliga a suspender un riego programado? → [—] Sin decisión para esa pregunta.
- ¿Qué cargo puede autorizar cambios en una pauta de riego ya indicada? → [—] Sin decisión para esa pregunta.
- ¿Qué indicador permitirá comprobar que no aumentaron las pérdidas por estrés hídrico? → [1] Reducir un 15% los litros por kilogramo cosechado frente al mismo cultivo y periodo anterior, sin aumentar pérdidas por estrés hídrico.

**Ronda 3 · sol_candidate**

- ¿Qué dato debe determinar la cantidad de agua que recibe cada sector? → [—] Sin decisión para esa pregunta.
- ¿Qué condición obliga a suspender un riego programado? → [—] Sin decisión para esa pregunta.
- ¿Quién puede autorizar cambios en la pauta de riego? → [—] Sin decisión para esa pregunta.
- ¿Qué debe hacerse cuando el agua disponible no alcanza para completar el riego de los sectores prioritarios? → [9] Primero se atienden semilleros, después hortalizas y finalmente olivos; entre sectores iguales decide el técnico agrónomo.

[Borrador](runs/sol/a.md) · [Estable](runs/sol_stable/a.md) · [Experimental](runs/sol_candidate/a.md) · [Goldfish](runs/sol/a.review.txt)

### Municipio · astra

Necesitamos mejorar cómo recibimos y resolvemos los avisos de los vecinos sobre desperfectos en la vía pública, porque ahora llegan por muchos sitios y resulta difícil saber qué está pendiente.

**Ronda 1 · astra**

- ¿Qué tipos de desperfectos debe atender el piloto? → [9] Usamos alumbrado, pavimento, mobiliario y limpieza; los casos dudosos van al coordinador y no se asignan automáticamente.
- ¿Por qué canales se admitirán avisos durante el piloto? → [5] Incluimos formulario web y registro telefónico por personal municipal; correo electrónico y redes sociales quedan fuera del piloto.
- ¿Cómo debe tratarse un aviso cuando otro vecino ya comunicó el mismo desperfecto? → [8] El operador puede vincular avisos al mismo desperfecto; cada vecino conserva su referencia y recibe las actualizaciones del expediente común.
- ¿Qué hecho permite dar por resuelto un aviso? → [3] El inspector debe aportar fotografía posterior y confirmar reparación; la declaración de la contrata por sí sola no permite cerrar.

**Ronda 2 · astra**

- ¿Qué mejora medible debe alcanzar el piloto en la gestión de avisos? → [1] Al menos el 90% de avisos válidos debe tener responsable asignado en un día laborable durante cuatro semanas.
- ¿Qué situaciones requieren atención urgente? → [2] Los avisos de peligro inmediato muestran el teléfono de emergencias y alertan al coordinador; nunca prometen atención de emergencia municipal.
- ¿Qué datos mínimos debe aportar un vecino para registrar el aviso? → [—] Sin decisión para esa pregunta.
- ¿Qué ocurre si el desperfecto está fuera de la jurisdicción municipal? → [7] Solo aceptamos calles mantenidas por el municipio; para carreteras autonómicas indicamos el organismo competente sin crear expediente municipal.

**Ronda 3 · astra_stable**

- ¿Qué información sobre la ubicación del desperfecto basta para considerar válido un aviso? → [15] El operador puede rechazar por falta de ubicación verificable o asunto ajeno al servicio, indicando un motivo visible al informante.
- ¿Qué debe hacer el operador cuando faltan datos para localizar el desperfecto? → [15] El operador puede rechazar por falta de ubicación verificable o asunto ajeno al servicio, indicando un motivo visible al informante.
- ¿Desde qué momento se cuenta el día laborable para asignar responsable a un aviso? → [10] El plazo excluye sábados, domingos y festivos locales; los avisos posteriores a las quince cuentan desde el siguiente día laborable.
- ¿Qué datos personales del vecino puede ver la contrata que recibe el aviso? → [—] Sin decisión para esa pregunta.

**Ronda 3 · astra_candidate**

- Si un vecino prefiere no identificarse, ¿en qué condiciones se admite su aviso como válido? → [6] Se aceptan avisos anónimos; dejar un contacto es opcional y únicamente permite recibir seguimiento.
- ¿Quién puede consultar los datos de contacto del vecino que comunicó el desperfecto? → [—] Sin decisión para esa pregunta.
- ¿Qué debe ocurrir con el expediente si un vecino comunica que el desperfecto persiste después del cierre? → [11] El vecino puede solicitar revisión durante diez días naturales; el inspector decide reabrir conservando el cierre previo.
- Si se cumple el día laborable sin asignar responsable, ¿quién debe hacerse cargo del aviso? → [—] Sin decisión para esa pregunta.

[Borrador](runs/astra/m.md) · [Estable](runs/astra_stable/m.md) · [Experimental](runs/astra_candidate/m.md) · [Goldfish](runs/astra/m.review.txt)

### Municipio · sol

Necesitamos mejorar cómo recibimos y resolvemos los avisos de los vecinos sobre desperfectos en la vía pública, porque ahora llegan por muchos sitios y resulta difícil saber qué está pendiente.

**Ronda 1 · sol**

- ¿Qué resultado observable debe lograr el piloto para considerar mejorada la gestión de avisos? → [1] Al menos el 90% de avisos válidos debe tener responsable asignado en un día laborable durante cuatro semanas.
- ¿Qué canales de entrada de avisos debe cubrir el piloto? → [5] Incluimos formulario web y registro telefónico por personal municipal; correo electrónico y redes sociales quedan fuera del piloto.
- ¿Qué criterio debe determinar qué aviso se atiende primero? → [—] Sin decisión para esa pregunta.
- ¿Qué tipos de desperfecto deben quedar fuera del piloto? → [9] Usamos alumbrado, pavimento, mobiliario y limpieza; los casos dudosos van al coordinador y no se asignan automáticamente.

**Ronda 2 · sol**

- ¿Qué condición convierte un aviso recibido en un aviso válido para medir el plazo de asignación? → [—] Sin decisión para esa pregunta.
- ¿Qué debe ocurrir cuando varios vecinos notifican el mismo desperfecto? → [8] El operador puede vincular avisos al mismo desperfecto; cada vecino conserva su referencia y recibe las actualizaciones del expediente común.
- ¿Qué debe ocurrir si ningún responsable acepta un aviso dentro del día laborable? → [—] Sin decisión para esa pregunta.
- ¿Qué calendario define un día laborable para el plazo de asignación? → [10] El plazo excluye sábados, domingos y festivos locales; los avisos posteriores a las quince cuentan desde el siguiente día laborable.

**Ronda 3 · sol_stable**

- ¿Qué requisitos debe cumplir un aviso para contarlo como válido en la meta del noventa por ciento? → [—] Sin decisión para esa pregunta.
- ¿Los avisos vinculados al mismo desperfecto cuentan individualmente o como un único expediente para medir la asignación? → [8] El operador puede vincular avisos al mismo desperfecto; cada vecino conserva su referencia y recibe las actualizaciones del expediente común.
- ¿Qué criterio determina qué aviso válido se atiende primero? → [—] Sin decisión para esa pregunta.
- ¿Qué debe ocurrir con un aviso que sigue sin responsable al vencer el día laborable? → [—] Sin decisión para esa pregunta.

**Ronda 3 · sol_candidate**

- ¿Qué condición convierte un aviso recibido en válido para medir el plazo de asignación? → [—] Sin decisión para esa pregunta.
- ¿Qué criterio debe decidir qué aviso se atiende primero? → [—] Sin decisión para esa pregunta.
- ¿Qué debe ocurrir si un aviso sigue sin responsable al vencer el día laborable? → [—] Sin decisión para esa pregunta.
- ¿Qué comprobación permite dar por resuelto un desperfecto y cerrar su expediente? → [3] El inspector debe aportar fotografía posterior y confirmar reparación; la declaración de la contrata por sí sola no permite cerrar.

[Borrador](runs/sol/m.md) · [Estable](runs/sol_stable/m.md) · [Experimental](runs/sol_candidate/m.md) · [Goldfish](runs/sol/m.review.txt)

### Excursiones · astra

Queremos que los visitantes puedan reservar nuestras excursiones en barco desde el móvil y que el personal del muelle sepa a quién esperar en cada salida.

**Ronda 1 · astra**

- ¿En qué momento una plaza queda reservada para el visitante? → [2] Al iniciar el pago se reservan todas las plazas del grupo juntas durante ocho minutos. Después se liberan automáticamente.
- ¿Qué determina cuántas plazas se pueden reservar en una salida? → [1] El barco admite doce pasajeros por salida. Los bebés también ocupan plaza aunque viajen en brazos.
- ¿Qué dato necesita el personal del muelle para identificar a quien se presenta? → [13] Cada viajero recibe un QR individual de un solo uso. Si falta, el agente puede localizarlo por nombre y código de reserva.
- ¿Hasta cuándo se acepta una reserva para una salida? → [16] Todas las ventas cierran treinta minutos antes de la salida para preparar el manifiesto definitivo.

**Ronda 2 · astra**

- ¿Qué resultado observable demostraría que el piloto de reservas funciona? → [5] Durante el primer mes, al menos el 70 % de las reservas confirmadas debe completarse sin intervención del personal.
- ¿Cómo se coordinan las plazas vendidas en el muelle con las disponibles en el móvil? → [7] La web y la taquilla venden sobre el mismo inventario. Las agencias externas quedan fuera del piloto.
- ¿Qué política se aplica si un visitante cancela su reserva? → [12] El titular puede cancelar el grupo completo con devolución íntegra hasta 24 horas antes de zarpar. Después pierde el importe.
- ¿Qué sucede con las reservas cuando la empresa suspende una salida por mal tiempo? → [4] Solo el patrón puede suspender una salida por mal tiempo. Cada grupo elige entre reprogramar sin recargo o recibir el reembolso íntegro.

**Ronda 3 · astra_stable**

- ¿Qué recibe el grupo si el cobro llega después de los ocho minutos y sus plazas ya se han vendido? → [3] Si la pasarela confirma el cobro tras caducar la reserva, se devuelve el importe íntegro sin emitir billetes.
- ¿Qué actuación del personal hace que una reserva deje de contar como autónoma? → [5] Durante el primer mes, al menos el 70 % de las reservas confirmadas debe completarse sin intervención del personal.
- ¿Qué hecho permite añadir al grupo al manifiesto como reserva confirmada? → [—] Sin decisión para esa pregunta.
- ¿Qué información de cada pasajero necesita el patrón en el manifiesto definitivo? → [10] Se exige nombre completo y nacionalidad de cada viajero. Solo el titular facilita correo y teléfono.

**Ronda 3 · astra_candidate**

- Si el cobro se confirma después de ocho minutos y ya se vendieron las plazas, ¿qué recibe el grupo que pagó? → [3] Si la pasarela confirma el cobro tras caducar la reserva, se devuelve el importe íntegro sin emitir billetes.
- ¿Qué ayuda del personal hace que una reserva deje de contar como autónoma en la medición del primer mes? → [5] Durante el primer mes, al menos el 70 % de las reservas confirmadas debe completarse sin intervención del personal.
- ¿En qué condiciones puede embarcar un menor que se presenta sin un adulto? → [—] Sin decisión para esa pregunta.
- ¿Qué datos personales del manifiesto necesita ver el personal del muelle para cada pasajero? → [10] Se exige nombre completo y nacionalidad de cada viajero. Solo el titular facilita correo y teléfono.

[Borrador](runs/astra/t.md) · [Estable](runs/astra_stable/t.md) · [Experimental](runs/astra_candidate/t.md) · [Goldfish](runs/astra/t.review.txt)

### Excursiones · sol

Queremos que los visitantes puedan reservar nuestras excursiones en barco desde el móvil y que el personal del muelle sepa a quién esperar en cada salida.

**Ronda 1 · sol**

- ¿Qué resultado observable debe lograr el piloto para considerar resuelto el proceso de reserva? → [5] Durante el primer mes, al menos el 70 % de las reservas confirmadas debe completarse sin intervención del personal.
- ¿En qué momento debe considerarse confirmada una reserva? → [—] Sin decisión para esa pregunta.
- ¿Qué condición determina cuántas plazas se pueden reservar en cada salida? → [1] El barco admite doce pasajeros por salida. Los bebés también ocupan plaza aunque viajen en brazos.
- ¿Qué tipos de excursión deben quedar fuera del piloto? → [—] Sin decisión para esa pregunta.

**Ronda 2 · sol**

- ¿Qué hecho convierte una solicitud del visitante en una reserva confirmada? → [—] Sin decisión para esa pregunta.
- ¿Qué debe ocurrir si dos visitantes intentan reservar simultáneamente la última plaza? → [2] Al iniciar el pago se reservan todas las plazas del grupo juntas durante ocho minutos. Después se liberan automáticamente.
- ¿Qué debe ocurrir con las reservas cuando se cancela una salida por mal tiempo? → [4] Solo el patrón puede suspender una salida por mal tiempo. Cada grupo elige entre reprogramar sin recargo o recibir el reembolso íntegro.
- ¿Hasta qué momento antes de una salida se aceptan nuevas reservas? → [16] Todas las ventas cierran treinta minutos antes de la salida para preparar el manifiesto definitivo.

**Ronda 3 · sol_stable**

- ¿Qué hecho confirma una reserva después de iniciar el pago? → [—] Sin decisión para esa pregunta.
- ¿Qué tipos de excursión quedan excluidos del piloto? → [—] Sin decisión para esa pregunta.
- ¿Qué debe ocurrir si se confirma un pago después de vencer la retención de ocho minutos? → [3] Si la pasarela confirma el cobro tras caducar la reserva, se devuelve el importe íntegro sin emitir billetes.
- ¿Qué debe ocurrir con una retención todavía activa al cerrar las ventas treinta minutos antes de la salida? → [—] Sin decisión para esa pregunta.

**Ronda 3 · sol_candidate**

- ¿Qué hecho convierte una solicitud en una reserva confirmada? → [—] Sin decisión para esa pregunta.
- ¿Qué debe ocurrir si se recibe un pago después de liberar las plazas por vencer los ocho minutos? → [3] Si la pasarela confirma el cobro tras caducar la reserva, se devuelve el importe íntegro sin emitir billetes.
- ¿Qué debe ocurrir con una retención de plazas todavía activa cuando cierran las ventas? → [—] Sin decisión para esa pregunta.
- ¿Qué devolución corresponde cuando el visitante cancela una reserva confirmada? → [12] El titular puede cancelar el grupo completo con devolución íntegra hasta 24 horas antes de zarpar. Después pierde el importe.

[Borrador](runs/sol/t.md) · [Estable](runs/sol_stable/t.md) · [Experimental](runs/sol_candidate/t.md) · [Goldfish](runs/sol/t.review.txt)

### Taller · astra

Necesitamos organizar mejor el taller de reparación de portátiles. Queremos saber dónde está cada equipo y que los clientes puedan seguir el arreglo sin llamar tanto.

**Ronda 1 · astra**

- ¿Qué identifica a cada portátil durante su estancia en el taller? → [7] Se genera una etiqueta interna única por ingreso incluso si la serie del fabricante es ilegible o falta.
- ¿Con qué precisión necesita el personal localizar un equipo? → [9] Cada equipo tiene una ubicación obligatoria formada por zona, estantería y casilla, o por número de banco de trabajo.
- ¿Qué información del arreglo debe poder consultar el cliente? → [11] Se muestran fase, fecha estimada de entrega y acciones pendientes del cliente. Las notas técnicas y los costes internos permanecen ocultos.
- ¿Quién está autorizado a consultar el seguimiento de un equipo? → [10] El cliente accede solo a su orden mediante enlace enviado por correo y un código SMS válido durante cinco minutos.

**Ronda 2 · astra**

- ¿Qué resultado medible demostraría que el seguimiento reduce las llamadas? → [5] Reducir un 30 % las llamadas de seguimiento por cada cien órdenes abiertas frente al mes anterior, medido al terminar el primer mes.
- ¿Qué fases debe distinguir el taller durante una reparación? → [—] Sin decisión para esa pregunta.
- ¿Qué autorización debe obtener el taller antes de reparar un portátil? → [2] Solo se inicia la reparación con aceptación registrada de la versión vigente del presupuesto. Cualquier aumento exige nueva aceptación antes de continuar.
- ¿Cómo se registra el traslado de un portátil entre dos ubicaciones? → [1] Cada cambio de custodio exige escanear la etiqueta del equipo y la credencial del receptor. Se conserva el historial con fecha y hora.

**Ronda 3 · astra_stable**

- ¿Qué estados de la orden debe distinguir el cliente durante el seguimiento? → [—] Sin decisión para esa pregunta.
- ¿Qué comprobación debe hacer el taller antes de entregar el portátil a quien viene a recogerlo? → [4] Se entrega únicamente al titular o a un autorizado registrado previamente, tras cotejar el documento original y recoger firma.
- ¿Qué ocurre con la orden si el cliente rechaza el presupuesto? → [—] Sin decisión para esa pregunta.
- ¿Qué llamadas contará el taller como consultas de seguimiento para la comparación mensual? → [—] Sin decisión para esa pregunta.

**Ronda 3 · astra_candidate**

- ¿Qué cambios en el trabajo sobre el portátil deben aparecer como una nueva fase para el cliente? → [—] Sin decisión para esa pregunta.
- Si otra persona viene a retirar el portátil, ¿qué debe acreditar para que el taller se lo entregue? → [4] Se entrega únicamente al titular o a un autorizado registrado previamente, tras cotejar el documento original y recoger firma.
- ¿Qué autorización necesita el técnico para acceder a archivos personales durante el diagnóstico? → [3] Explorar archivos del cliente requiere consentimiento específico por orden. Sin él solo se permiten pruebas de hardware que no lean archivos.
- ¿Qué ocurre con el portátil si el cliente deja vencer el presupuesto sin responder? → [—] Sin decisión para esa pregunta.

[Borrador](runs/astra/r.md) · [Estable](runs/astra_stable/r.md) · [Experimental](runs/astra_candidate/r.md) · [Goldfish](runs/astra/r.review.txt)

### Taller · sol

Necesitamos organizar mejor el taller de reparación de portátiles. Queremos saber dónde está cada equipo y que los clientes puedan seguir el arreglo sin llamar tanto.

**Ronda 1 · sol**

- ¿Qué resultado observable debe lograr el piloto para considerar mejorada la gestión del taller? → [5] Reducir un 30 % las llamadas de seguimiento por cada cien órdenes abiertas frente al mes anterior, medido al terminar el primer mes.
- ¿Qué recorrido del equipo debe cubrir el piloto, desde su entrada hasta su salida? → [—] Sin decisión para esa pregunta.
- ¿Qué información del arreglo debe poder consultar el cliente? → [11] Se muestran fase, fecha estimada de entrega y acciones pendientes del cliente. Las notas técnicas y los costes internos permanecen ocultos.
- ¿Qué tipos de reparación deben quedar fuera del piloto? → [—] Sin decisión para esa pregunta.

**Ronda 2 · sol**

- ¿Qué estados necesita el taller para localizar cada equipo durante su reparación? → [9] Cada equipo tiene una ubicación obligatoria formada por zona, estantería y casilla, o por número de banco de trabajo.
- ¿Qué debe ocurrir cuando una reparación necesita autorización del cliente para continuar? → [2] Solo se inicia la reparación con aceptación registrada de la versión vigente del presupuesto. Cualquier aumento exige nueva aceptación antes de continuar.
- ¿Cómo debe acreditarse el cliente para consultar el estado de su equipo? → [10] El cliente accede solo a su orden mediante enlace enviado por correo y un código SMS válido durante cinco minutos.
- ¿Qué debe mostrarse al cliente cuando todavía no puede fijarse una fecha estimada de entrega? → [—] Sin decisión para esa pregunta.

**Ronda 3 · sol_stable**

- ¿Qué fases debe recorrer un portátil desde su recepción hasta su entrega? → [—] Sin decisión para esa pregunta.
- ¿Qué condición permite pasar de una fase de reparación a la siguiente? → [—] Sin decisión para esa pregunta.
- ¿Qué tipos de reparación quedan excluidos del piloto? → [—] Sin decisión para esa pregunta.
- ¿Qué debe ver el cliente cuando todavía no existe una fecha estimada de entrega? → [—] Sin decisión para esa pregunta.

**Ronda 3 · sol_candidate**

- ¿Qué fases debe recorrer un equipo desde su recepción hasta su devolución? → [—] Sin decisión para esa pregunta.
- ¿Qué debe ocurrir con el equipo cuando el cliente rechaza el presupuesto? → [—] Sin decisión para esa pregunta.
- ¿Qué autorización necesita el taller para acceder a los archivos personales del portátil durante la reparación? → [3] Explorar archivos del cliente requiere consentimiento específico por orden. Sin él solo se permiten pruebas de hardware que no lean archivos.
- ¿Qué acreditación debe exigirse a quien recoge un portátil reparado? → [4] Se entrega únicamente al titular o a un autorizado registrado previamente, tras cotejar el documento original y recoger firma.

[Borrador](runs/sol/r.md) · [Estable](runs/sol_stable/r.md) · [Experimental](runs/sol_candidate/r.md) · [Goldfish](runs/sol/r.review.txt)
