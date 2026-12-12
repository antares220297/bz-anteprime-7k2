# Fondo del menu mobile: blocco «Negozio di Cento»

Proposta di design, 12 dicembre 2026, aggiornata dopo le due modifiche chieste da Michael (pallino di stato e giorno relativo). Mockup: `menu-fondo.html` (copia salvata dell'anteprima 213222326610 con il menu aperto; l'interruttore in basso cambia stato (Chiuso domani / Chiuso lunedì / Riapre oggi / Aperto), oppure `?stato=domani|lunedi|oggi|aperto`).
Non si costruisce niente finché Michael non dà l'OK.

## Problema
Sotto Cerca / Account / Carrello c'è una pillola «Chiuso · riapre domenica alle 9:30» con il puntino rosato, e sotto l'indirizzo. Senza un soggetto sembra che sia chiuso tutto il sito.

## Scelte
- Via la pillola. Resta una riga di testo, piccola e secondaria, con davanti il pallino di stato: verde `#7fb48a` quando è aperto, rosato `#c98a7e` (lo stesso della pillola di oggi) quando è chiuso. Il pallino prende il posto dell'icona negozio. Nessun alone e nessuna animazione.
- La riga comincia con «Negozio di Cento», così è chiaro che si parla del negozio fisico.
- Un filetto sottile separa le funzioni online (Cerca / Account / Carrello, che restano identiche) dal blocco del negozio, che sta sotto ed è più piccolo.
- Icona: solo Phosphor Regular 2.1.1 già nel tema (`snippets/bz-icon.liquid`), `location_on` (map-pin) sull'indirizzo. Nessuna icona nuova o disegnata. Il pallino è un cerchio CSS, non un'SVG.
- La riga di stato resta un link a `/pages/il-negozio`, come oggi la pillola. Nessuna sottolineatura, nessun colore oro sul testo: non deve sembrare una chiamata all'azione.
- L'indirizzo resta testo semplice, non apre le mappe: aprire le mappe spingerebbe la visita in negozio, e il sito deve spingere l'acquisto online. Chi vuole le indicazioni le trova nella pagina «Il negozio».
- Nessuna animazione.

## Struttura (solo dentro `.phone-bottom` in `sections/bz-header.liquid`)
```html
<div class="phone-bottom bz-shop-info">
  <a class="bz-shop-info__link" href="{{ visit_url }}">
    <span class="bz-shop-info__icon"><span class="bz-shop-info__dot" aria-hidden="true"></span></span>
    <span class="bz-shop-info__text"><span class="bz-shop-info__name">Negozio di Cento</span> <span class="bz-shop-info__sep" aria-hidden="true">·</span> <span class="bz-shop-info__state" data-shop-state>…</span></span>
  </a>
  <p class="bz-shop-info__addr"><span class="bz-shop-info__icon">{% render 'bz-icon', name: 'location_on' %}</span><span>{{ settings.bz_address | default: 'Via Marcello Provenzali 1, 44042 Cento FE' | escape }}</span></p>
</div>
```
`visit_url` resta quello di oggi (`pages['il-negozio']`, fallback `/pages/il-negozio`).
Il testo iniziale di `[data-shop-state]` reso dal server può essere vuoto o «orari»: lo script lo sostituisce al caricamento, come fa oggi con «Orari».

## Misure e stile
| Elemento | Valore |
|---|---|
| `.phone-bottom.bz-shop-info` | padding 20px 0 0; margin-top 4px; bordo sopra 1px `rgba(238,231,219,.12)`; fondo trasparente |
| `.bz-shop-info__link` | flex, align-items flex-start, gap 10px; min-height 44px; padding 10px 0; Figtree 400 14px/1.45; colore `#cdc4b4`; nessuna sottolineatura |
| `.bz-shop-info__name` | `#eee7db`, peso 500, `white-space: nowrap` |
| `.bz-shop-info__sep` | «·», `#958d7f`, padding 0 2px |
| `.bz-shop-info__state` | `#cdc4b4`, peso 400, uguale in tutti gli stati (mai rosso) |
| colonna icona `.bz-shop-info__icon` | 18×20, flex:none, contenuto centrato; sulla riga di stato è allineata alla prima riga di testo |
| pallino `.bz-shop-info__dot` | 8×8, `border-radius:50%`, centrato nella colonna da 18 px, quindi sulla stessa colonna del map-pin dell'indirizzo; chiuso `#c98a7e` (contrasto 6,56:1 su `#141312`), aperto `#7fb48a` (7,77:1); nessun bordo, nessun alone, nessuna animazione |
| classe `is-open` su `.bz-shop-info` | presente solo quando il negozio è aperto: porta il pallino da rosato a verde |
| `.bz-shop-info__addr` | flex, align-items center, gap 10px; margine 0; padding 0 0 4px; Figtree 400 13px/1.45; testo e icona `#958d7f` (contrasto 5,65:1 su `#141312`) |
| icona map-pin | 18×18, `#958d7f` |
| focus da tastiera sul link | outline 2px `#c9a96e`, offset 3px |

Cerca / Account / Carrello (`.bz-mobile-tools`): nessuna modifica.
A 430 px la riga sta su una riga sola. A 360 e 320 va a capo dopo «riapre»: la seconda riga resta allineata al testo, non sotto l'icona (flex con icona fissa). Nessun overflow orizzontale.

## Testi per stato
| Stato | Pallino | Testo della riga |
|---|---|---|
| Aperto | verde `#7fb48a` | Negozio di Cento · aperto fino alle 19:30 |
| Aperto, chiude entro 30 minuti | verde `#7fb48a` | Negozio di Cento · aperto fino alle 19:30 (uguale: è ancora aperto) |
| Chiuso, riapre più tardi oggi (pausa pranzo) | rosato `#c98a7e` | Negozio di Cento · chiuso, riapre oggi alle 16:00 |
| Chiuso, riapre il giorno dopo | rosato `#c98a7e` | Negozio di Cento · chiuso, riapre domani alle 9:30 |
| Chiuso, riapre tra 2–7 giorni | rosato `#c98a7e` | Negozio di Cento · chiuso, riapre lunedì alle 9:30 (nome del giorno) |
| Chiuso, nessuna riapertura nei prossimi 7 giorni | rosato `#c98a7e` | Negozio di Cento · chiuso |

Il pallino da solo non basta a chi non distingue i colori: lo stato è scritto per esteso nel testo («aperto» / «chiuso»).

Gli orari negli esempi sono quelli veri. Il formato dell'ora resta quello attuale (`fmt`: «9:30», «16:00»). «oggi», «domani» e i nomi dei giorni sono minuscoli.

Nota sugli orari veri: oggi domenica e lunedì sono chiusi tutto l'anno, tranne dal 1 al 24 dicembre, quando il codice li apre. Quindi stasera, sabato 12 dicembre, la riga dice «riapre domani alle 9:30». Un sabato sera fuori da dicembre, con domenica e lunedì chiusi, dice «riapre martedì alle 9:30»; «riapre lunedì» vale solo se il lunedì è aperto (o aperto per un'eccezione).

## Giorno di riapertura relativo: come lo calcola il builder
La differenza si conta in **giorni di calendario in ora di Roma**, non in blocchi di 24 ore. Alle 23:50 di sabato, una riapertura domenica alle 9:30 è «domani», anche se mancano meno di 10 ore.

`status()` oggi cerca già la prossima apertura con lo stesso criterio, ma restituisce solo l'etichetta: `when = 'oggi'` se riapre in giornata, altrimenti `when = DAYS[date.day]`, cioè il nome del giorno, sia per domani sia per dopo. Da `s.more` quindi non si può distinguere «domani». `status()` non va modificata, perché serve alle pillole delle altre pagine. Il builder rifà la stessa ricerca nel codice nuovo del menu, tenendo il numero di giorni:

```js
// now = romeNow(): { day, min, y, mo, d } già in ora di Roma.
// rangesFor(date) applica già, in quest'ordine: bz_hours_exceptions per quella data
// (riga "AAAA-MM-GG" da sola, "closed" o "chiuso" = chiuso; altrimenti gli orari scritti dopo la data),
// poi gli orari settimanali, poi l'apertura di dicembre (1–24 dicembre, domenica e lunedì aperti 09:30-12:30,16:00-19:30).
// shiftDate(now, offset) somma giorni alla data di calendario (Date.UTC), quindi non risente dell'ora legale.
function nextOpening(now) {
  const later = rangesFor(now).find(([start]) => now.min < start);
  if (later) return { offset: 0, start: later[0], day: now.day };
  for (let offset = 1; offset <= 7; offset++) {
    const date = shiftDate(now, offset);
    const r = rangesFor(date);
    if (r.length) return { offset, start: r[0][0], day: date.day };
  }
  return null;
}
function reopenLabel(next) {
  if (next.offset === 0) return 'oggi';
  if (next.offset === 1) return 'domani';
  return DAYS[next.day]; // lunedì, martedì…
}
```

Eccezioni (`bz_hours_exceptions`): siccome la ricerca passa da `rangesFor`, valgono da sole. Un giorno chiuso per eccezione viene saltato e il conteggio prosegue; un giorno aperto per eccezione conta come riapertura. Esempio: sabato sera, domenica aperta per dicembre, ma eccezione «domenica chiuso» e lunedì aperto → `offset` 2 → «riapre lunedì». Il testo usa sempre l'ora della prima fascia di quel giorno (`next.start`).

## Logica e dati: com'è oggi
- Gli orari arrivano dalle impostazioni del tema `bz_hours_mon` … `bz_hours_sun` e `bz_hours_exceptions`, stampate in `<script type="application/json" id="bz-hours">` da `snippets/bz-hours.liquid` (`part: 'boot'`), incluso in `sections/bz-header.liquid`. Oggi: domenica e lunedì vuoti (chiusi), martedì–sabato `09:30-12:30,16:00-19:30`; dal 1 al 24 dicembre il codice apre anche domenica e lunedì con lo stesso orario.
- `assets/bz-v411c.js`, funzione `status()`, calcola lo stato in ora di Roma e restituisce `{ open, closing, state, more, text, key, ranges }`. `paintBadges()` riscrive ogni 60 secondi l'HTML di **tutti** gli elementi `[data-open-badge]`, quindi anche la pillola del menu.
- Nel menu la pillola è `{% render 'bz-open-badge', variant: 'compact', linked: true, url: visit_url %}`.

## Cosa deve cambiare il builder
1. In `sections/bz-header.liquid`, dentro `.phone-bottom`, togliere il render di `bz-open-badge` e mettere la struttura sopra. L'indirizzo resta `settings.bz_address`.
2. In `assets/bz-v411c.js`, dentro `paintHours()` (o accanto a `paintBadges()`), aggiungere l'aggiornamento di `[data-shop-state]` usando la stessa `status()`:
   - `s.open` → `aperto fino alle ` + fine della fascia in corso (la fascia di `s.ranges` con `start <= s.min < end`);
   - chiuso → calcolare `nextOpening(now)`; se trovato: `chiuso, riapre ` + `reopenLabel(next)` + ` alle ` + `fmt(next.start)`;
   - chiuso senza riapertura nei prossimi 7 giorni → `chiuso`.
   Scrivere con `textContent`, e solo se il testo è cambiato. Sul contenitore `.bz-shop-info` aggiungere la classe `is-open` quando `s.open` è vero e toglierla quando è chiuso: il CSS del pallino la usa per il colore.
3. Il nuovo elemento **non** deve avere `data-open-badge`, altrimenti `paintBadges()` lo riscrive con la vecchia pillola.
4. Aggiungere il CSS della tabella, con prefisso `.bz-header-section` come le regole vicine. Le vecchie regole `.phone-bottom .open-badge` possono restare: non trovano più nulla nel menu.
5. Senza JavaScript: mostrare «Negozio di Cento · orari» oppure lasciare la riga con il solo «Negozio di Cento». Scegliere la prima se il builder preferisce un testo utile.

## Cosa non toccare
- Le voci del menu e il loro ordine (decise da Simona), l'intestazione del menu, Cerca / Account / Carrello.
- `snippets/bz-open-badge.liquid`, `status()` e le pillole orari delle altre pagine (negozio, contatti, chi siamo, carrello): restano come sono.
- Gli orari nelle impostazioni del tema.
- Niente merge né deploy sul live: solo il tema di anteprima, dopo l'OK di Michael.

## Dove compare
Il menu hamburger (e quindi questo blocco) esiste sotto i 1024 px. Controllato a 430, 360, 320 e anche a 768: stesso risultato.

## Verifica per il builder
Menu aperto con un tocco a 430, 360 e 320; stati con `?now=`: per esempio `2026-12-12T20:00` (sabato sera di dicembre: chiuso, riapre domani alle 9:30, pallino rosato), `2026-11-14T20:00` (sabato sera fuori dicembre: chiuso, riapre martedì alle 9:30), `2026-11-15T20:00` (domenica sera fuori dicembre: chiuso, riapre martedì alle 9:30), `2026-12-12T13:30` (chiuso, riapre oggi alle 16:00), `2026-12-12T17:00` (aperto fino alle 19:30), `2026-12-12T19:10` (chiude entro 30 minuti). Il link porta a «Il negozio». Nessun errore in console.
