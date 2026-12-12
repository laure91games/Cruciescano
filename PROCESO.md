# Cruciescaño · cómo se publica el crucigrama de cada día

El juego (`index.html`) no se toca. Cada día se añade **un tablero nuevo al final de `noticias.json`** y se sube a GitHub (rama `main`). GitHub Pages publica la web sola en 1–2 minutos en https://laure91games.github.io/Cruciescano/.

El juego solo muestra el tablero de hoy a partir de las **19:00 (hora de Madrid)**, así que se puede subir antes sin que nadie lo vea.

## 1. Noticias

- Usa **solo noticias del mismo día**, de política y actualidad española.
- Medios permitidos (desde el 9 dic 2026): **El País, ABC, El Mundo y EFE**. Fuente principal: `titulares.json` (ver §10), que se actualiza solo con los RSS de esos medios y trae titular y enlace de cada noticia. EFE queda de respaldo (páginas de Infobae, ver abajo).
- Escoge las 10 noticias (o protagonistas) más relevantes y variadas: Gobierno, oposición, autonomías, tribunales, Congreso…
- Cada palabra lleva un enlace a **la noticia completa** (`u`) y el medio (`m`): "El País", "ABC", "El Mundo" o "EFE". Con `titulares.json` el enlace `u` es el del propio titular. Mezcla medios (máx. 3 del mismo) para mantener la neutralidad.
  - **Nunca** se enlaza la página resumen «Temas del día de EFE» (ni «Hoy será noticia», agendas o resúmenes parecidos). Sirven para descubrir los temas, pero luego hay que buscar el artículo de cada noticia, por ejemplo buscando su titular.
  - **Fuente para descubrir temas (desde el 9 dic 2026):** la página diaria de agencias de Infobae (material de EFE, titulares por epígrafe): `https://www.infobae.com/espana/agencias/AAAA/MM/DD/<díasemana>-<D>-de-<mes>-de-AAAA/`, con el día anterior en la ruta. Tampoco se enlaza: solo sirve para elegir temas.
  - Las noticias completas de EFE pueden estar en efe.com o reproducidas en infobae.com/espana/agencias/… Comprueba que el texto es de EFE (lleva «(EFE)» al principio o la firma de EFE); Infobae también publica teletipos de Europa Press, y esos no valen.
  - Si no encuentras la noticia completa de una palabra, cambia de noticia.
- Neutralidad política estricta: describe hechos, sin opiniones ni burlas.

## 2. Palabras

- **Política: 8 noticias + 2 de contexto.** Las de contexto son palabras atemporales de la vida política (Congreso, Senado, Constitución, institución, cargo…), con `"m":"Contexto"` y sin `u`. Máximo 2 por tablero (el validador lo comprueba).
- **Exactamente 10 palabras** (cada una vale hasta 10 puntos, total 100), de 3 a 9 letras, en MAYÚSCULAS, solo A–Z y Ñ, sin tildes. Por ejemplo, "Torró" se escribe TORRO.
- Prioriza apellidos de protagonistas, siglas o conceptos clave de la noticia.
- **Ninguna palabra puede repetirse nunca** (ni en días distintos), igual que en Deporte. Antes de elegirlas, lista todas las palabras ya usadas en `noticias.json`. Si el protagonista ya salió, usa otra palabra de la noticia (su cargo, el lugar, el organismo…). El validador lo comprueba.

## 3. Pistas (`p`, siempre 3, de difícil a fácil)

1. Pista **críptica**, corta e ingeniosa, con doble sentido. Ej.: "Se despide de los morados."
2. Pista con **dato de la noticia** de hoy. Ej.: "Al dejar el liderazgo, anunció una asamblea de su partido para marzo."
3. **Definición clara**, con `___` donde va la palabra. Ej.: "Ione ___, hasta ahora secretaria general de Podemos."

La palabra no puede aparecer escrita en sus pistas.

## 4. Resumen (`res`)

Una frase neutral, de unas 15–25 palabras, que cuente la noticia. Sale en la pantalla final.

## 5. Tablero

Genera la colocación con:

```
python3 tools/gen.py PALABRA1,PALABRA2,PALABRA3,...
```

Te da (palabra, fila, columna, dirección), con A = horizontal y D = vertical, y un dibujo del tablero.

- Tienen que entrar las 10. Si el generador coloca menos (la primera cifra del resultado), cambia la palabra que sobra por otra de la misma noticia; las palabras muy cortas (3 letras) y sin vocales comunes encajan peor.
- El tablero tiene como máximo 11×11.

## 6. Formato de la entrada

```json
{"fecha":"2026-12-05","t":"Actualidad · 5 dic","nota":"Noticias del sábado 5 de diciembre de 2026","w":[
 {"a":"PALABRA","r":0,"c":0,"d":"A","p":["críptica","dato de hoy","definición con ___"],"res":"Resumen neutral.","m":"EFE","u":"https://..."}
]}
```

## 7. Comprobar y subir

```
python3 tools/validar.py
```

Tiene que decir `OK`. Después, commit y push a `main`.

## 8. Crucisport (Deporte): reglas fijas

- Cada tablero: 10 palabras = **7 noticias** (solo titular, sin `u`) + **3 de trivia** deportiva (`"m":"Trivial"`; datos atemporales y muy conocidos). Si faltan noticias, más trivia; nunca menos de 3. Fuentes de Deporte, por orden: 1) **página diaria de agencias de Infobae** (material de EFE, sección de deportes, `"m":"EFE"`; patrón `https://www.infobae.com/espana/agencias/AAAA/MM/DD/<díasemana>-<D>-de-<mes>-de-AAAA/`, con el día anterior en la ruta; leer la de hoy y la de ayer); 2) **DAZN España** (https://www.dazn.com/es-es/news, `"m":"DAZN"`); 3) Infobae «Temas del día de EFE» (`"m":"EFE"`); 4) búsquedas web de titulares de ayer. (Desde el 9 dic 2026 la fuente 0 es `titulares.json`, ver §10: prensa con enlace.) Marca, AS, Eurosport y ESPN no se pueden leer desde aquí. El tablero sale a las 10:00 y trata de las noticias del día anterior (y de las primeras horas de hoy): son válidas, aunque la página sea una copia guardada. Si faltan noticias en DAZN y EFE, se buscan titulares de ayer con la búsqueda web antes de rellenar con trivial; la trivia es el último recurso.
- **Ninguna palabra puede repetirse entre tableros de Deporte** (ni en días distintos). Antes de elegir palabras, mira las ya usadas en `noticias-deporte.json`.
- `t` = `Deporte · D dic`; `nota` = `Deporte del <día> D de <mes> de <año>`.
- Si se cambia un tablero que ya jugó alguien, guarda el antiguo en `alt` (los que ya jugaron lo conservan).
- Comprobar siempre antes de subir: `python3 tools/validar_deporte.py` (debe decir `OK`).

## 9. Calidad (obligatorio desde el 9 dic 2026, Política y Deporte)

### Elegir las noticias
- **Relevancia primero**: las que abren el día o más comentadas (decisiones del Gobierno, votaciones, sentencias, cifras económicas; en deporte, resultados y fichajes grandes). Fuera: sucesos menores, comunicados rutinarios, agendas y efemérides.
- **Variedad**: como máximo 2 noticias del mismo tema, protagonista, partido o competición. Mezcla ámbitos (Gobierno, oposición, tribunales, autonomías, economía; en deporte, fútbol y otros deportes).
- **La palabra es lo esencial de la noticia**: protagonista, lugar, cifra clave u organismo, no un detalle menor. La noticia tiene que entenderse sola.
- **Lee la noticia completa antes de escribir las pistas.** No inventes datos. Si algo no está confirmado en el texto, cambia de noticia.

### Escribir las pistas
1. **Críptica**: corta (8 palabras como máximo), con un juego real: doble sentido, humor suave o un giro. No una definición disfrazada. Nunca a costa de una persona. No repitas la misma estructura ("Se despide de…") dos días seguidos. Sola no debe resolver la palabra. Sin sujetos vagos ("un español", "un joven") ni giros que lleven a pensar en otra respuesta: si la palabra es un equipo, la pista no debe parecer que pide una persona.
2. **Dato**: un hecho concreto y comprobable de la noticia de hoy (qué, quién, cuánto, dónde), en una frase. Sin vaguedades del tipo "protagonista de la actualidad". No repite lo que dice la críptica.
3. **Definición**: clara y reconocible, con `___`, de modo que solo una respuesta posible encaje con esa longitud. Hasta 15 palabras.
- **Progresión real**: cada pista acerca más que la anterior; la tercera siempre resuelve.
- **Redacción**: español correcto, con tildes y puntuación, sin faltas ni mayúsculas gratuitas, tono neutro y ameno. No repitas palabras clave entre las tres pistas.
- **Resumen (`res`)**: 15–25 palabras, qué ha pasado y por qué importa, sin copiar la pista de dato.
- **Trivial (Deporte)**: cultura deportiva muy conocida y atemporal; pistas con doble sentido deportivo, no datos que cambien con el tiempo.

### Antes de subir (lista final)
1. ¿Cada noticia está en la portada o entre lo más destacado de EFE/DAZN de hoy?
2. ¿Hay como máximo 2 del mismo tema?
3. Leídas como jugador: ¿la 1.ª no resuelve y la 3.ª sí, para cada palabra?
4. ¿Alguna pista suena a relleno o es ambigua? Reescríbela.
5. Ortografía y tildes revisadas en pistas y resúmenes.
6. Validador en `OK` (`validar.py` o `validar_deporte.py`).

## 10. Titulares de prensa por RSS (`titulares.json`)

- Los RSS de El País, ABC, El Mundo, Marca y As no se pueden leer desde la sesión de Claude, pero sí desde GitHub Actions. El flujo `.github/workflows/rss.yml` (07:05 y 15:05 UTC cada día, y a mano con "Run workflow") ejecuta `tools/rss.py` y guarda en `titulares.json` solo titular, enlace, fecha y medio (campos `t`, `u`, `f`, `medio`, `tema`). `estado` dice qué feeds han funcionado.
- Para leerlo: `git pull` y abrir `titulares.json` (o `https://raw.githubusercontent.com/laure91games/Cruciescano/main/titulares.json`). Filtra por `tema` ("politica" o "deporte") y por fecha `f` (RFC 822): Política, las de hoy; Deporte, las de ayer y las primeras horas de hoy.
- Política: `"m"` = "El País", "ABC", "El Mundo" o "EFE" y `"u"` = el enlace del titular. Deporte: `"m"` = "Marca", "As", "El País", "ABC", "El Mundo", "EFE" o "DAZN"; los de prensa llevan `"u"`; EFE y DAZN, solo titular; la trivia, sin enlace.
- Solo se usa el titular (y lo que dice) para escribir pistas; nunca se copia el texto de la noticia. Si el archivo es antiguo o falta un medio, se usan las fuentes de respaldo (Infobae/EFE, DAZN).
