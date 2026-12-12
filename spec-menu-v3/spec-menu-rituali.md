# Menu: sottomenu «Pietre e rituali» e «Cura di sé», mobile e desktop

Proposta di design v3, 12 dicembre 2026, con le correzioni approvate da Michael sulla v2. Solo proposta: niente build, niente scritture su repo o Shopify.
Versioni precedenti: `menu-rituali.v1.html` / `spec-menu-rituali.v1.md`, `menu-rituali.v2.html` / `spec-menu-rituali.v2.md`.
Mockup: `menu-rituali.html`, copia salvata dell'anteprima 213222326610. Parte con il menu mobile aperto e «Pietre e rituali» espanso. Il branch `revisione-simona` non è cambiato dall'ultimo commit delle 20:28 (ora di Roma).

Screenshot:
- `prima-dopo-430.png`, `prima-dopo-320.png`: a sinistra l'anteprima attuale, a destra la proposta, con «Pietre e rituali» aperto.
- `dopo-430-terzo-aperto.png`: «Gioielli con pietre» aperto.
- `cura-430.png`: prima e dopo di «Cura di sé».
- `desktop-1440.png`: tendina desktop «Pietre e rituali».

## Righe visibili nel sottomenu aperto (uguali a 430, 360 e 320 px)
| Sottomenu | Prima | Dopo | Dopo, con un terzo livello aperto |
|---|---|---|---|
| Pietre e rituali | 18 righe (764 px) | **9 righe** (408 px): Vedi tutto, Rituali, Gioielli con pietre, Mala tibetani, Pietre e cristalli, Pendoli, Candele, Incensi e Brucia Incensi, Statue e statuette | 13 righe con «Gioielli con pietre» aperto (600 px) |
| Cura di sé | 36 righe (1620 px) | **8 righe** (364 px): Vedi tutto, Viso, Corpo, Capelli, Igiene e bagno, Ayurveda, Oli e profumi, Tè e tisane | 15 righe con «Viso» aperto (700 px) |

## Regole
1. **Righe alte almeno 44 px.** Tutte le righe di secondo e terzo livello sono alte 44 px, comprese le righe «Vedi tutto» e «Vedi tutti…». Misurato a 430, 360 e 320 px: ogni riga è 44 px.
2. **Riga ripetuta tolta.** Sparisce la riga `li.bz-menu-all` che il tema aggiunge in cima («Pietre e rituali», «Cura di sé»). Il tocco sull'etichetta della voce madre apre e chiude l'accordion come oggi.
3. **«Vedi tutto» in cima.** È la prima riga del sottomenu aperto: in «Pietre e rituali» sta sopra «Rituali», in «Cura di sé» sopra «Viso». Porta allo stesso URL della riga tolta:
   - Pietre e rituali → `/collections/oggettistica-e-idee-regalo`
   - Cura di sé → `/collections/all?filter.p.product_type=Cosmetici&filter.p.product_type=Oli+e+profumi&filter.p.product_type=T%C3%A8+e+tisane`
   
   Il «Vedi tutto» in fondo e il suo filetto sono tolti.
4. **Una sola azione per riga.** Una voce di secondo livello che ha sottovoci non è più un link. Tutta la riga, etichetta e chevron, è un `<button type="button" class="bz-menu-sub-toggle" aria-expanded="false" aria-controls="<id del gruppo>">`. Toccare qualsiasi punto della riga apre o chiude le sottovoci e non apre mai la pagina.
   - Il chevron è il Phosphor caret-down del primo livello, 18 px, oro, a destra. Da aperto ruota di 180°.
   - Un solo terzo livello aperto per sottomenu. Chiudendo la voce madre, i terzi livelli tornano chiusi.
   - Le voci senza sottovoci restano link semplici.
   - Verificato con tocchi reali a 430 px: tocco sull'etichetta «Gioielli con pietre» → si apre, l'URL non cambia e il menu resta aperto. Tocco sul chevron di «Incensi e Brucia Incensi» → si apre e chiude «Gioielli con pietre». Tocco nella zona destra della riga «Statue e statuette» → si apre. Invio da tastiera → apre e chiude, con il focus visibile (contorno oro 2 px).
5. **Link alla pagina madre dentro il gruppo.** La prima sottovoce di ogni gruppo aperto è un link alla pagina della voce madre, con il testo della tabella qui sotto.
6. **Stile delle righe «Vedi tutto» e «Vedi tutti…»**, uguale al secondo e al terzo livello:
   - testo oro `#c9a96e`, Figtree 500;
   - 15 px al secondo livello, 14 px al terzo;
   - dopo il testo, Phosphor arrow-right 14 px (`arrow_forward` in `snippets/bz-icon.liquid`), a 6 px dal testo;
   - nessun riquadro e nessun fondo;
   - allineate al testo del loro livello: secondo livello x = 46 px, terzo livello x = 62 px.
7. **Terzo livello:** rientrato di 16 px, 14 px, avorio tenue `#cdc4b4`, righe da 44 px.
8. **Movimento:** apertura con `grid-template-rows` da 0fr a 1fr (0,24 s) più `opacity` (0,2 s); rotazione del chevron con `transform`. Con `prefers-reduced-motion: reduce` le transizioni sono spente. Il gruppo chiuso è `inert`, così le sue voci non ricevono il focus da tastiera.
9. **Ordine di Simona** invariato. «Rituali» è la prima voce di categoria in «Pietre e rituali», subito sotto «Vedi tutto», e punta a `/pages/rituali`.

## Testi «Vedi tutti…» (prima sottovoce di ogni gruppo)
| Voce madre | Link alla pagina | Testo |
|---|---|---|
| Gioielli con pietre | `/collections/gioielli-con-pietre` | Vedi tutti i gioielli |
| Incensi e Brucia Incensi | `/collections/incensi-e-brucia-incensi` | Vedi tutti gli incensi |
| Statue e statuette | `/collections/statuette` | Vedi tutte le statue |
| Viso | `/collections/cosmetica` | Tutti i prodotti viso |
| Corpo | `/collections/cosmesi-corpo` | Tutto per il corpo |
| Igiene e bagno | `/collections/cura-della-persona` | Tutto per igiene e bagno |
| Ayurveda | `/collections/ayurveda` | Tutto l'Ayurveda |
| Oli e profumi | `/collections/essenze-e-brucia-essenze` | Tutti gli oli e profumi |

In cima ai due sottomenu: «Vedi tutto».

## Desktop (1440 px), stessa logica
- «Vedi tutto» è la prima riga della tendina, con sotto il filetto che oggi sta sotto la riga ripetuta.
- «Rituali» è subito sotto.
- Le voci madre con sottovoci («Gioielli con pietre», «Incensi e Brucia Incensi», «Statue e statuette», e in «Cura di sé» Viso, Corpo, Igiene e bagno, Ayurveda, Oli e profumi) sono **etichette e non link**: `<span class="bz-menu-label">`, stesso carattere delle altre voci, cursore normale.
- La prima sottovoce di ogni gruppo è il link «Vedi tutti…» della tabella.
- I terzi livelli restano sempre visibili su desktop.
- Il markup è generato una volta sola da `snippets/bz-menu.liquid` per desktop e mobile. Quindi il bottone esiste solo nel pannello mobile (`#bz-mobile`); su desktop la stessa voce è l'etichetta `span`. In alternativa si può usare un solo markup con il bottone anche su desktop, disattivato via CSS: più fragile, non lo consiglio.

## Cosa è codice e cosa è Admin
**Codice**
- `snippets/bz-menu.liquid`:
  - non stampare più `li.bz-menu-all`;
  - prima riga di ogni sottomenu: `li.bz-menu-vedi` con «Vedi tutto →» verso `link.url` della voce madre;
  - voci di secondo livello con figli: bottone con `aria-expanded` e `aria-controls` nel pannello mobile, `span.bz-menu-label` su desktop;
  - prima sottovoce di ogni gruppo: link «Vedi tutti…» verso l'URL della voce madre.
- CSS del menu: stile delle righe «Vedi…», righe da 44 px, terzo livello richiudibile, regole desktop, `prefers-reduced-motion`, focus visibile.
- JS (`assets/bz-v411c.js`): apertura e chiusura dal bottone di riga, un solo terzo livello aperto per sottomenu, `inert` sui gruppi chiusi, chiusura dei terzi livelli quando si chiude la voce madre o il menu.
- `sections/bz-header.liquid`: nessuna modifica.

**Admin**
- Solo l'aggiunta di «Rituali» → `/pages/rituali` come prima voce figlia di «Pietre e rituali» nel menu `bz-menu-v2`.
- I testi «Vedi tutti…» possono stare nel codice, in una mappa per handle della voce madre, oppure in un campo del menu. Consiglio la mappa nel codice, con ripiego «Vedi tutto» se manca la voce.
- I menu sono condivisi da tutti i temi: «Rituali» comparirebbe anche sul sito live. Va aggiunta quando `/pages/rituali` esiste.
