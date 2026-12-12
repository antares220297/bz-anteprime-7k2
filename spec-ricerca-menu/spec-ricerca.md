# Spec ricerca: tendina, filtri, ricerca vuota e 404 (Benessere Zen)

Solo proposta di design, nessun codice di tema scritto, nulla scritto su Shopify o sul repo.
Mockup: `ricerca.html`, `vuota-404.html` (stati con una barra «Mockup» in alto; `?shot` la nasconde). Screenshot in `shots/`.
Riferimento: anteprima tema 213222326610 (branch revisione-simona, PR #32), letta in sola lettura il 12/12/2026.

## 0. Cosa ho verificato nell'anteprima (fatti, non ipotesi)

1. **Oggi non c'è nessuna ricerca mentre scrivi.** La lente dell'header è un link (`a[data-bz-header-search] href="/search"`), la riga «Cerca» in fondo al menu mobile (`.bz-mobile-tools`) è un link a `/search`. Il campo esiste solo nella pagina `/search` (sezione `bz-search`, form con campo + «Cerca», `type=product` e `options[prefix]=last` nascosti).
2. `/search/suggest.json` funziona, ma **non basta**: max 10 prodotti in tutto, nessun totale, nessun conteggio per tipo, titoli grezzi con il claim («Ametista | Stimola l'Intuizione») invece del nome vetrina che usano le card. Per «ametista» `collections` e `queries` tornano vuoti; per «tormalina» una sola query («tormalina nera»), per «ossidiana» nessuna. Quindi niente collezioni né query suggerite: sarebbero riempitivi.
3. **I filtri nativi su /search funzionano già.** `/search?q=ametista&type=product&filter.p.product_type=Bracciali` dà 7 risultati (su 29). La sezione `bz-search` però non mostra nessuna interfaccia. I conteggi per tipo restano interi anche con un filtro attivo (stessa logica di `/collections/all`, dove con «Bracciali» attivo gli altri tipi mostrano ancora 39, 52, 18…).
4. **Il motore è già tollerante agli errori.** «ametsta» → 31 risultati, «tormalna» → 9, «ametistina» → 36, «quarzzzo» → 60. Lo zero vero arriva solo con parole che nel negozio non esistono (spirulina, cammello, pizza → 0). Quindi un elenco di correzioni a mano non serve (vedi 3).
5. I 29 risultati di «ametista» per `product_type`: Bracciali 7, Ciondoli 5, Pietre burattate 4, Pietre grezze 3, Mala 2, Cosmetici 2, Pendoli 1, Oli e profumi 1, Oggettistica 1, Candele 1, Incensi e smudge 1, Collane 1. 5 su 29 sono esauriti. Nel catalogo (714 prodotti) 1 prodotto ha il tipo vuoto.
6. Tempi misurati: `/search/suggest.json` 0,13 s; `/search?…&section_id=…` 0,30 s (la pagina intera 0,45 s).
7. I cerchi delle categorie della home (`.category-row`) hanno CSS legato a `.bz-page-home`: fuori dalla home non si vedono come cerchi.
8. Il pager della pagina risultati oggi perde parametri: il link «Pagina successiva» è `/search?page=2&q=ametista` (senza `type`/`options[prefix]`).

## 1. Ricerca mentre scrivi

### 1.1 Dove si apre (due ingressi veri, un solo componente)
- **Lente dell'header** (tutte le larghezze) e **riga «Cerca» del menu mobile**: invece di andare a `/search`, aprono la ricerca. Il `href="/search"` resta come ripiego senza JS. Dal menu: chiudere il menu e aprire la ricerca nello stesso tocco (il focus sul campo deve partire dentro il gesto dell'utente, altrimenti iOS non apre la tastiera).
- Sulla pagina `/search` la lente apre la stessa ricerca con la parola già scritta. Il campo della pagina resta com'è (ricerca classica con «Cerca»), non cambia.
- Motivo: se la lente porta a `/search` la prima lettera si scrive solo dopo un caricamento e su iPhone la tastiera non si apre da sola. Con la ricerca che si apre sopra, un tocco e si scrive.

### 1.2 Struttura e misure
- **Telefono (< 1024)**: foglia a tutta pagina sopra l'header (`position:fixed; inset:0; height:100dvh`, mai `vh`), sfondo #141312. In alto la riga campo + chiudi, sotto la lista che scorre, in fondo il bottone fisso. Così con la tastiera aperta il bottone resta sempre visibile.
- **Campo**: altezza 48, pillola, bordo 1px rgba(238,231,219,.24), sfondo #1c1b19, testo 16px (mai meno: zoom iOS), lente Phosphor 20px a 16px dal bordo sinistro (testo parte a 44px), a fuoco bordo oro #c9a96e.
- **Chiudi**: bottone 44×44, icona X Phosphor 24px, a destra del campo.
- **Riga prodotto**: link intero alto min 64px (≥ 44), padding 8/10, raggio 14, foto 48×48 raggio 10 `object-fit:cover`, nome Figtree 15/1.3 peso 500 colore #cdc4b4, max 2 righe (`line-clamp:2`), prezzo Baskervville 17px #eee7db `white-space:nowrap` allineato a destra, gap 12. La parte scritta dall'utente nel nome è in `<mark>` senza sfondo, #eee7db peso 600 (non oro: l'oro è già nelle etichette di gruppo e nel bottone).
- **Etichetta gruppo**: Figtree 12/600, maiuscolo, letter-spacing .12em, oro #c9a96e; a destra il numero dei risultati del gruppo in 12px #958d7f. Non è un link.
- **Max per gruppo**: **3 righe**, a tutte le larghezze (un solo numero, niente logica per larghezza). Se un solo gruppo ha risultati, fino a 5 righe.
- **Bottone «Vedi tutti i N risultati»**: pillola oro piena #c9a96e, testo #17140f Figtree 15/600, altezza 48, icona Phosphor arrow-right 20px. Telefono: largo come lo schermo (padding 20), fisso in fondo con bordo sopra 1px rgba(238,231,219,.11) e `padding-bottom: calc(12px + env(safe-area-inset-bottom))`. Desktop: sotto le colonne, a sinistra, larghezza min 300.
- **600–1023**: stessa foglia del telefono, colonna centrata larga max 680.
- **≥ 1024 (provato a 1024 e 1440)**: fascia a tutta larghezza dall'alto (copre barra annunci e header), campo largo 720 centrato, X a 40px dal bordo destro, sotto **tre colonne** Pietre | Gioielli | Oggetti (griglia `repeat(var(--n),1fr)` con `--n` = gruppi non vuoti, gap 40, contenitore max 1200 padding 40). Con un solo gruppo la colonna è larga max 560. Ombra `0 28px 60px rgba(0,0,0,.55)` e velo rgba(14,13,12,.72) sul resto della pagina. A 1024 i nomi vanno su 2 righe: previsto.
- **Z-index** sopra header e carrello (mockup: 2000). Bloccare lo scroll della pagina sotto (`html{overflow:hidden}` + `overscroll-behavior:contain` sulla lista).

### 1.3 Gruppi: quale campo usare
**Campo: `product.type` (= `product_type` di Shopify).** Non le collezioni (un prodotto sta in più collezioni, il gruppo sarebbe ambiguo) e non i tag.

| Gruppo | Valori di product_type |
|---|---|
| **Pietre** | Pietre burattate, Pietre grezze |
| **Gioielli** | Bracciali, Ciondoli, Collane, Mala |
| **Oggetti** | tutto il resto: Pendoli, Candele, Portacandele, Oggettistica, Incensi e smudge, Oli e profumi, Cosmetici, Tè e tisane, Sali da bagno (e tipo vuoto) |

La mappa sta in **un solo snippet** (es. `snippets/bz-search-groups.liquid`) usato sia dalla tendina sia dalle pillole dei filtri. Un tipo nuovo finisce da solo in «Oggetti». Su «ametista»: Pietre 7, Gioielli 15, Oggetti 7 (somma 29, verificata sui dati reali).

### 1.4 Dati: come arrivano
**Una sola richiesta, Section Rendering API sulla ricerca vera:**
```
GET /search?q={q}&type=product&options[prefix]=last&section_id=bz-psearch
```
- Nuova sezione `sections/bz-psearch.liquid` (non messa in nessun template, solo per questa richiesta). Dentro: `{% paginate search.results by 24 %}`, ciclo sui prodotti, gruppo da `product.type` con lo snippet della mappa, fino a 3 per gruppo (disponibili prima degli esauriti), conteggi per gruppo sommando i valori di `search.filters` (filtro `product_type`), totale = `search.results_count`. Risponde già in HTML pronto da inserire.
- Perché non `suggest.json`: non dà il totale per «Vedi tutti i 29», non dà i conteggi per gruppo, taglia a 10 e i gruppi verrebbero sbilanciati, e restituisce i titoli grezzi. Con la ricerca vera la tendina e la pagina risultati danno sempre gli stessi numeri e lo stesso ordine, e i typo sono già gestiti.
- Nome da mostrare: **lo stesso della card** (nome vetrina; riusare la logica di `snippets/bz-product-card.liquid`; ripiego: titolo fino a « | »). Prezzo come la card. Foto `featured_image | image_url: width: 128` (2× di 48, ok per la regola 1,5×), `alt=""` (il nome è già nel testo).
- Esaurito: riga dopo i disponibili del suo gruppo, foto e nome a opacità .55, al posto del prezzo «Esaurito» (13px #958d7f).
- **Limite noto**: i gruppi si riempiono dai primi 24 risultati per pertinenza. Con ricerche molto larghe (es. «quarzo rosa», 48 risultati) un gruppo potrebbe non comparire pur avendo prodotti; il conteggio sul bottone resta corretto e le pillole filtro li mostrano. Se la cosa pesa si passa a 3 richieste filtrate in parallelo: non per ora.
- Se `search.filters` non fosse disponibile dentro la sezione resa via API: ripiego, conteggi dai 24 risultati e etichetta senza numero. Da controllare per primo in build.

### 1.5 Comportamento
- **Minimo 2 caratteri** (spazi tolti). Sotto: stato «prima di scrivere».
- **Debounce 200 ms**, `AbortController` per annullare la richiesta precedente, cache in memoria per parola, timeout 4 s.
- **Caricamento**: la prima volta tre gruppi scheletro (foto + due barre + prezzo, anima solo l'opacità .4↔.85 in 1,2 s). Dalla seconda in poi i risultati vecchi restano e vanno a opacità .6 finché arrivano i nuovi (niente salti di layout). Con `prefers-reduced-motion` niente animazione, opacità fissa .6.
- **Nessun risultato**: titolo «Nessun risultato per «parola»», riga «Prova con un'altra parola, oppure scegli una categoria.», sotto le 8 categorie come pillole 40px (area di tocco 44 con `::before{inset:-2px 0}`, come `.bz-formats`). Niente bottone «Vedi tutti».
- **Errore di rete/timeout**: una riga «La ricerca veloce non risponde. Premi Invio per cercare.» e Invio funziona come ricerca classica.
- **Prima di scrivere**: solo la riga già esistente nel tema «Cerca un mala, una pietra, un ciondolo.».
- **Invio**: se c'è una riga evidenziata la apre, altrimenti invia il form a `/search?q=…&type=product&options[prefix]=last`.
- **Chiusura**: X, tasto Esc, tocco sul velo (desktop), scelta di un link. Alla chiusura il focus torna alla lente (o alla riga «Cerca» del menu) che l'ha aperta. Niente gestione del tasto Indietro in questa versione.
- **Animazione apertura**: solo `opacity` e `transform: translateY(-8px→0)`, 220 ms, easing `cubic-bezier(.2,.7,.2,1)`; velo solo `opacity` 200 ms. `prefers-reduced-motion`: nessuna transizione.

### 1.6 Accessibilità (pattern combobox con listbox)
- Campo: `role="combobox" aria-expanded aria-controls="ps-list" aria-autocomplete="list" aria-haspopup="listbox" aria-activedescendant autocomplete="off" autocapitalize="off" spellcheck="false" enterkeyhint="search" type="search"`; `<label>` vera (anche se nascosta) «Cerca nel negozio».
- Lista: `role="listbox"`, ogni gruppo `role="group" aria-labelledby=<etichetta>`, ogni riga `role="option"` con `id` univoco e `aria-selected`; anche il bottone «Vedi tutti» è un `option` (si raggiunge con le frecce).
- Tastiera: ↓/↑ spostano la riga attiva (`aria-activedescendant` sul campo, il focus resta nel campo), si gira dall'ultima alla prima, Invio apre la riga attiva, Esc chiude, Tab porta a bottone «Vedi tutti» → X → campo (focus intrappolato nella foglia). Riga attiva: sfondo #201e1b + contorno 2px #e3cb95 (provato nel mockup con ↓↓).
- Area per gli screen reader `role="status" aria-live="polite"`: «29 risultati. Usa le frecce per scorrere.» / «Nessun risultato».
- Foglia: `role="dialog" aria-modal="true" aria-label="Cerca nel negozio"`; il resto della pagina `inert` mentre è aperta.
- Contrasti: #cdc4b4 e #eee7db su #141312 > AAA; oro #c9a96e su #141312 ≈ 8:1; testo #17140f su oro ≈ 8:1.

### 1.7 Icone (solo Phosphor Regular 2.1.1, `viewBox 0 0 256 256`, `fill=currentColor`)
magnifying-glass (20px), x (24px), arrow-right (20px). Sono già nel mockup; i path coincidono con `@phosphor-icons/core@2.1.1`. La lente dell'header e della riga «Cerca» del menu restano quelle che ci sono.

## 2. Filtri nella pagina risultati

**Decisione: filtri nativi Shopify, parametro `filter.p.product_type`, nessuna logica propria.** Già attivi (vedi 0.3).

- **Componente**: lo stesso delle collezioni, `nav.bz-formats > ul > li > a` (40px, bordo 1px, a fuoco/attiva oro pieno #c9a96e con testo #17140f, numero in 12px). Stesse classi, stesso CSS: nessun componente nuovo. Posizione: tra il titolo «N risultati per «parola»» e la griglia.
- **Pillole**: **Tutti N · Pietre N · Gioielli N · Oggetti N**, con i numeri sommati dai valori di `search.filters`. Una pillola con 0 si nasconde; se resta un solo gruppo la riga sparisce.
- **Link**: «Tutti» = ricerca senza `filter.*`; ogni gruppo = tanti `&filter.p.product_type=<valore>` quanti sono i tipi del gruppo (Oggetti sono 9 valori: l'URL è lungo ma corretto, lo fa già il menu «Cura di sé»). Tutti i link portano `q`, `type=product` e `options[prefix]=last`. Pillola attiva (`aria-current="true"`) quando l'insieme dei `product_type` selezionati coincide con quello del gruppo. Sono link veri: ricarica la pagina, niente JS.
- Titolo e conteggio seguono da soli (`search.results_count` è già filtrato): con Gioielli «15 risultati per «ametista»».
- **Paginazione**: i link del pager devono portare i filtri, `q`, `type` e `options[prefix]` (oggi li perdono: vedi 0.8).
- **Telefono**: la riga scorre in orizzontale con la sfumatura ai lati, come in collezione; a 430 entrano tutte e 4, a 360 e 320 la quarta si scopre scorrendo. La pillola attiva deve essere visibile all'apertura (`scrollIntoView({inline:'center'})` al caricamento).
- **Da correggere nel CSS**: l'oro pieno della pillola attiva è un `::after` con `z-index:-1`; sulla sezione di ricerca (sfondo pieno) su desktop spariva (pillola vuota). Soluzione già nel mockup: `isolation:isolate` sul `.bz-formats` dentro la ricerca.
- **Ordinamento: non lo propongo.** Per una ricerca l'ordine per pertinenza è quello giusto, un menu «Ordina» aggiungerebbe un controllo che quasi nessuno usa sui 29 pezzi. Se Simona lo vuole: dopo il lancio.
- Gli altri filtri (prezzo, disponibilità) non si mostrano.

## 3. Ricerca senza risultati e 404

**Stesso layout per le due pagine**: titolo (Baskervville, parola in corsivo oro nella ricerca), una riga, campo di ricerca, **i cerchi delle categorie**. Niente prodotti a caso, niente bottone.

| | Ricerca senza risultati | 404 |
|---|---|---|
| Titolo | Nessun risultato per *«parola»* | Questa pagina non c'è |
| Riga | Prova con un'altra parola, oppure scegli una categoria. | Il link è cambiato o non esiste più. Cerca qui, oppure scegli una categoria. |
| Campo | quello esistente, già con la parola (sta sopra al titolo, come in ogni pagina di ricerca) | stesso campo, vuoto, sotto la riga; placeholder «Cerca…» |
| Sotto | cerchi categorie | cerchi categorie |

- **Cerchi**: **gli stessi della home** (`.category-row`, 8 voci nell'ordine di Simona: Mala, Bracciali, Ciondoli, Pietre, Palo santo, Incensi, Candele, Portagioielli, con gli stessi link e foto). Riusare lo snippet/blocco della home, non copiare l'HTML. Il CSS oggi è sotto `.bz-page-home .category-row`: allargare il selettore anche a `.bz-empty .category-row` (o un wrapper). Telefono: riga che scorre (4 cerchi interi + uno tagliato = invito a scorrere), desktop: 8 cerchi a tutta larghezza come in home.
- **«Forse cercavi: …» non si fa, e dico perché**: il motore di Shopify corregge già i refusi (ametsta 31 risultati, tormalna 9, ametistina 36), quindi la pagina vuota compare solo per parole fuori catalogo (spirulina, anello se non c'è…) e lì una correzione non esiste. Un elenco fatto a mano sarebbe un testo da mantenere per un caso che non capita. Se in futuro capitasse, la soluzione più semplice è chiamare `/search/suggest.json` con le prime 4 lettere: da valutare dopo il lancio.
- **Pagina `/search` senza parola** (oggi mostra 3 braccialetti a caso): **non toccata** in questa proposta; consiglio lo stesso trattamento (riga «Cerca un mala, una pietra, un ciondolo.» + cerchi). Da confermare (domanda 4).
- **404**: resta un vero 404 (nessun redirect). Si toglie dalla sezione `bz-404` la griglia di 4 prodotti e il bottone «Vedi i gioielli»; restano titolo e testo modificabili dal tema.
- Su ricerca vuota il `<h1>` usa il testo reale di `search.terms | escape` (mai HTML grezzo).

## 4. Testi usati (da rivedere)
Tendina: «Cerca un mala, una pietra, un ciondolo.» (già nel tema) · «Pietre» «Gioielli» «Oggetti» · «Vedi tutti i 29 risultati» / «Vedi il risultato» (se 1) · «Esaurito» · «Nessun risultato per «spirulina»» · «Prova con un'altra parola, oppure scegli una categoria.» · «La ricerca veloce non risponde. Premi Invio per cercare.» · aria: «Cerca nel negozio», «Chiudi la ricerca», «Risultati», «Filtra per tipo», «29 risultati. Usa le frecce per scorrere.».
Filtri: «Tutti» «Pietre» «Gioielli» «Oggetti».
Vuota/404: vedi tabella sopra. Nessun claim di salute, nessun accenno a negozio fisico o Cento nelle pagine (il piè di pagina del tema resta com'è).

## 5. Cosa NON toccare
Header (tranne il comportamento di clic su lente e riga «Cerca» del menu), ordine e voci del menu (decise da Simona), carrello, card prodotto, footer, newsletter, form della pagina `/search` (campo + «Cerca»), struttura del 404 reale, `search.json` oltre a quanto scritto sopra, qualsiasi tema live. Nessun merge, nessun deploy, nessun dato scritto su Shopify.

## 6. Collaudo da fare in build (oltre ai controlli normali)
Tocco vero sulla lente e sulla riga «Cerca» del menu a 390 e 430 (tastiera iOS che si apre), scrittura «ametista» → 3 gruppi e «Vedi tutti i 29 risultati», frecce/Invio/Esc, parola senza risultati, rete lenta (scheletro) e rete spenta (riga d'errore), 320/360/430/768/1024/1440 senza overflow, VoiceOver sul combobox, `prefers-reduced-motion`, pillole con filtro attivo e pagina 2 che mantiene il filtro, 404 che risponde ancora 404.

## 7. Stima per il builder
Sezione + snippet mappa + resa Liquid 2–3 h · JS combobox (debounce, abort, cache, tastiera, focus, scroll lock) 4–5 h · CSS foglia/colonne/stati 2–3 h · aggancio lente e menu 1 h · filtri nella sezione ricerca (pillole + pager con parametri) 2–3 h · vuota + 404 + selettore cerchi 1,5–2 h · collaudo 2–3 h. **Totale circa 15–19 ore**, un solo lavoro per un solo builder.

## 8. Domande aperte per Michael
1. **Nome del terzo gruppo.** «Oggetti» contiene anche candele, incensi, cosmetici, oli e tè: «Oggetti» non è esatto. Alternativa corta: «Casa e cura». Tengo «Oggetti» come richiesto finché non decide.
2. **Ricerca che si apre sopra la pagina** (consigliata) oppure lente che porta alla pagina `/search` con il campo già a fuoco e la tendina sotto (meno lavoro, ma su iPhone la tastiera non si apre da sola).
3. **«Forse cercavi»**: confermi che non serve, dato che Shopify corregge già i refusi?
4. **Pagina `/search` senza parola**: togliere anche lì i 3 braccialetti a caso e mettere i cerchi?
5. **Ordinamento**: lo lasciamo fuori?
6. **Dati**: 1 prodotto ha il tipo vuoto (finirebbe in «Oggetti»), e gli esauriti compaiono in fondo al loro gruppo: va bene mostrarli?
