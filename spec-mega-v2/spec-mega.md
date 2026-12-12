# Mega menu desktop v2 — «Pietre e rituali» e «Cura di sé»
Mockup: `mega-v2/mega.html` (copia dell'anteprima e0f6aad + CSS e JS in fondo). Solo desktop **≥1024px**. Il mobile non cambia: il markup mobile (`scope` ≠ desk) resta identico, il JS lavora solo dentro `.main-nav`.
File pronti da copiare: `bz-menu-mega.css` (nel CSS dell'header, dentro `@media (min-width:1024px)`) e `bz-menu-mega.js` (nuovo asset, caricato con `defer` dalla sezione header).

## 1. Liquid — `snippets/bz-menu.liquid` (una sola aggiunta)
Dentro `<ul class="bz-menu-sub">`, **prima** del `<li class="bz-menu-vedi">` di primo livello, solo per il menu desktop:
```liquid
{%- if scope == 'desk' -%}
  {%- assign ph = 'Cerca nel negozio…' -%}
  {%- if link.title contains 'Pietre' -%}{%- assign ph = 'Cerca tra pietre, gioielli, incensi…' -%}{%- elsif link.title contains 'Cura' -%}{%- assign ph = 'Cerca tra creme, saponi, oli…' -%}{%- endif -%}
  <li class="bz-menu-search"><form action="{{ routes.search_url }}" method="get" role="search"><label><span class="bz-vh">Cerca nel negozio</span>{% render 'bz-icon', name: 'magnifying_glass' %}<input type="search" name="q" placeholder="{{ ph }}" autocomplete="off" autocapitalize="off" spellcheck="false" enterkeyhint="search"></label></form></li>
{%- endif -%}
```
Icona: Phosphor magnifying-glass (la stessa `.ps-lens` della sheet; se il nome nello snippet `bz-icon` è diverso, usare quello). Il resto del markup v3 non cambia.

## 2. Colonne e pannello
- Il JS (`pack()`) raggruppa, **senza riordinare nulla**, i figli di `.bz-menu-sub` in **blocchi**: un gruppo con figli = 1 blocco; una serie di voci semplici consecutive = 1 blocco. I blocchi riempiono le colonne in ordine; si va a capo colonna quando righe attuali + righe del blocco > **8** (`MAX_ROWS`; il blocco Ayurveda da 10 righe sta da solo). Righe di un gruppo = etichetta + «Vedi tutti…» + figli.
- Ogni colonna è un `<li class="bz-menu-col"><ul>…</ul></li>` creato dal JS (il mobile non lo vede). Senza JS resta la lista in una colonna sola, ancora utilizzabile.
- Risultato con il menu attuale: Pietre e rituali = 4 colonne [Gioielli] [Mala, Pietre e cristalli, Pendoli, Candele] [Incensi e smudge] [Statuette e casa]; Cura di sé = 5 colonne [Viso] [Corpo + Capelli] [Igiene e bagno] [Ayurveda] [Oli e profumi + Tè e tisane].
- Griglia del pannello: `grid-template-columns: repeat(var(--bz-cols), minmax(0,200px))`, `column-gap:32px`. `--bz-cols` lo imposta il JS. Riga 1 = striscia (ricerca a sinistra su 2 colonne, «Vedi tutto →» a destra), riga 2 = divisore (`::before`, margine 16px sopra e 20px sotto), riga 3 = colonne.
- Larghezza = contenuto: `width:max-content`, `max-width:calc(100% - 2*var(--side))`; padding **24px sopra, 28px ai lati, 28px sotto**. Aspetto invariato: sfondo `var(--card)`, bordo 1px `var(--line)`, raggio 14px, ombra `0 16px 40px #0007`.
- Posizione: il JS (`place()`, all'evento `toggle` di `details`, e al `resize`) mette `left` = bordo sinistro della voce aperta, limitato tra `--side` (28px) e (larghezza header − 28px − larghezza pannello). `top` resta `100%` dell'header, come oggi.
- Ritmo: righe 30px (`min-height:30px; padding:0`), 16px tra un blocco e l'altro, nessun rientro dei figli. Font come oggi: etichetta 15/500 avorio #eee7db (non link), voci semplici 15/400 avorio, «Vedi tutti…» 14/500 oro #c9a96e, figli 14/400 #cdc4b4. Hover dei link avorio: #c9a96e.
- Il tema nasconde i `<li>` senza link (`li:not(:has(a)){display:none}`): per `.bz-menu-search` serve il `display:block` esplicito che c'è nel CSS.

## 3. Campo di ricerca (riuso, niente di nuovo)
- Aspetto: altezza 40px, pillola (`border-radius:999px`), bordo `rgba(238,231,219,.24)`, sfondo #1c1b19, icona lente 18px a sinistra, testo 14px; focus = bordo oro. Come `.ps-field input` della sheet, ma 40 invece di 48. Il selettore del CSS è lungo apposta: deve battere `html .bz-scope input:not([type=hidden])…` del tema, che altrimenti impone 44px e padding 20px.
- Comportamento: è un `<form action="/search" method="get">` con `name="q"`, quindi Invio o JS spento portano a `/search?q=…`.
- Riuso della sheet esistente: **`#ps` / `#ps-input` / `[data-bz-header-search]` di `assets/bz-psearch.js`** (nessuna modifica a quel file). `openSearch()` è privata, ma il suo gestore di click (in capture) apre la sheet per qualsiasi elemento con `[data-bz-open-search]`. Il nostro JS (`toSheet()`) fa: chiude il pannello (`details.open=false`), `document.querySelector('[data-bz-header-search]').click()`, poi scrive il testo in `#ps-input`, lancia `new Event('input',{bubbles:true})` (la sheet parte con `schedule()` e fa il fetch `/search?q=…&section_id=bz-psearch`) e svuota il campo del menu.
- Quando: **click/tap sul campo** apre la sheet vuota; **digitare** (arrivando con Tab) la apre con il testo. Il solo Tab sul campo non la apre, per non rubare il focus a chi naviga da tastiera. Esc nella sheet la chiude come oggi.
- Testato nel mockup: click → sheet aperta e focus in `#ps-input`; digitando «quarzo» il testo arriva nella sheet (il fetch dei risultati nel mockup locale va in errore perché /search non esiste sul server locale: da verificare sull'anteprima vera); Tab + digitazione ok; Esc chiude pannello e sheet.

## 4. Misure (viewport reale, banner cookie chiuso)
| | larghezza pannello | fondo pannello | margine dal fondo |
|---|---|---|---|
| Pietre 1440x900 | 954px (sinistra 451 = voce) | 453px | **447px** |
| Cura 1440x900 | 1186px (sinistra 226, limitato a destra) | 543px | **357px** |
| Pietre 1280x800 | 954px (sinistra 298, limitato a destra) | 453px | **347px** |
| Cura 1280x800 | 1186px (sinistra 66, limitato a destra) | 543px | **257px** |
Larghezza = N·200 + (N−1)·32 + 56. Controllo a 1024x768: Cura 968px, colonne 156px ciascuna (`minmax(0,200px)` si stringe), «Tutto per igiene e bagno» va a capo su due righe, margine 225px. Nessuno scroll interno, nessun overflow orizzontale ≥1280.

## 5. Da non toccare
Mobile (`#bz-mobile`, `.mobile-content`), ordine di Simona, testi «Vedi tutto» / «Vedi tutti…», apertura hover/click, focus ed Esc di `details`.
