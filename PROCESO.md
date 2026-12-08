# Cruciescaño · cómo se publica el crucigrama de cada día

El juego (`index.html`) no se toca. Cada día se añade **un tablero nuevo al final de `noticias.json`** y se sube a GitHub (rama `main`). GitHub Pages publica la web sola en 1–2 minutos en https://laure91games.github.io/Cruciescano/.

El juego solo muestra el tablero de hoy a partir de las **19:00 (hora de Madrid)**, así que se puede subir antes sin que nadie lo vea.

## 1. Noticias

- Usa **solo noticias del mismo día**, de política y actualidad española.
- Medio permitido, y ningún otro: **EFE** (desde el 8 dic 2026, tanto en Política como en Deporte; antes también ABC, El Mundo y El País). Para buscarlo, pon "EFE" en la búsqueda.
- Escoge las 10 noticias (o protagonistas) más relevantes y variadas: Gobierno, oposición, autonomías, tribunales, Congreso…
- Cada palabra lleva un enlace a **la noticia completa** (`u`) y el medio (`m`), escrito exactamente "EFE".
  - **Nunca** se enlaza la página resumen «Temas del día de EFE» (ni «Hoy será noticia», agendas o resúmenes parecidos). Sirven para descubrir los temas, pero luego hay que buscar el artículo de cada noticia, por ejemplo buscando su titular.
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

- Cada tablero: 10 palabras = **7 noticias** (solo titular, sin `u`) + **3 de trivia** deportiva (`"m":"Trivial"`; datos atemporales y muy conocidos). Si faltan noticias, más trivia; nunca menos de 3. Fuente principal de Deporte desde el 8 dic 2026: **DAZN España** (https://www.dazn.com/es-es/news, `"m":"DAZN"`); segunda opción EFE (Infobae «Temas del día de EFE», `"m":"EFE"`). Marca, AS, Eurosport y ESPN no se pueden leer desde aquí. Solo titulares de hoy (la página indica «hace X horas»). Si faltan noticias verificadas, se rellena con trivial.
- **Ninguna palabra puede repetirse entre tableros de Deporte** (ni en días distintos). Antes de elegir palabras, mira las ya usadas en `noticias-deporte.json`.
- `t` = `Deporte · D dic`; `nota` = `Deporte del <día> D de <mes> de <año>`.
- Si se cambia un tablero que ya jugó alguien, guarda el antiguo en `alt` (los que ya jugaron lo conservan).
- Comprobar siempre antes de subir: `python3 tools/validar_deporte.py` (debe decir `OK`).
