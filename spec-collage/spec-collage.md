# Collage dei set — proposta di griglia (prima/dopo)

Solo proposta, niente build. Si tiene il collage attuale (un pezzo grande a sinistra, due piccoli a destra impilati). Cambiano solo proporzioni, spazi e raggi. Le foto restano quelle del sito, non ritoccate.

## Dove vive il collage
- **Non è nel tema dell'anteprima.** Ho controllato il repo `antares220297/benessere-zen`, branch `revisione-simona` (sola lettura): nessuna regola `rc-collage`. Anche l'HTML dell'anteprima 213222326610 (home, collezioni, pagina prodotto Pietra di Luna) non contiene `rc-collage`. Nella home i set sono nella sezione rituali con **una sola foto** (`ritual-shot`), non un collage.
- Il collage attuale è nel mockup della pagina **Rituali**: `/workspace/bz-rituali/rituali.html` (card dei set) e `/workspace/bz-rituali/rituale-pietra-di-luna.html` (prima slide della galleria e miniatura). È la pagina che Michael ha visto. Il markup nasce in `/workspace/bz-rituali/build.py` (funzione `collage`).
- Markup: `.bz-product-tile__media > .rc-collage > span.rc-a|rc-b|rc-c > img`.
- File da modificare quando si costruirà: il CSS del collage nella pagina Rituali (e poi il componente equivalente nel tema, quando la pagina verrà portata lì).

## Misure attuali (dal browser, mockup Rituali)
| | 430 px | 320 px | 1440 px |
|---|---|---|---|
| Card (larghezza) | 189 | 134 | 331 |
| Riquadro immagine (quadrato, raggio 10 px) | 173 × 173 | 118 × 118 | 315 × 315 |
| Padding interno della card attorno all'immagine | 8 | 8 | 8 |
| Colonne | 2fr / 1fr → 114 + 57 | 77,3 + 38,7 | 208,7 + 104,3 |
| Righe | 85,5 + 85,5 | 58 + 58 | 156,5 + 156,5 |
| Gap | 2 | 2 | 2 |
| Padding interno del collage | 0 | 0 | 0 |
| Pezzo grande | 114 × 173 (rapporto 0,66) | 77,3 × 118 (0,66) | 208,7 × 315 (0,66) |
| Pezzi piccoli | 57 × 85,5 (0,67) | 38,7 × 58 (0,67) | 104,3 × 156,5 (0,67) |
| Raggio dei riquadri | 0 (tagliati solo dal raggio 10 dell'immagine) | 0 | 0 |
| object-fit / posizione | cover / centro | cover / centro | cover / centro |
| Sfondo dei riquadri | #ebe6de (regola aggiunta in fondo al CSS, sovrascrive #0d0c0b) | | |
| Sfondo del gap | #141312 | | |

Galleria della pagina set: stesso collage, gap 3 px nella slide e 1 px nelle miniature.

### Perché sembra sbilanciato (3 righe)
1. Colonne 2/3 + 1/3: i due riquadri piccoli sono rettangoli stretti in verticale (rapporto circa 0,67), quindi le foto quadrate vengono tagliate ai lati e bracciali e ciondoli perdono i bordi.
2. Il gap è di 2 px e non c'è margine interno: il collage arriva a filo del bordo arrotondato, mentre la card ha 8 px di respiro attorno. I riquadri hanno angoli vivi e solo il raggio esterno dell'immagine li taglia, quindi gli angoli esterni risultano diversi tra loro.
3. Le foto hanno sfondi molto diversi (ardesia, legno, grigio chiaro): nei riquadri stretti il contrasto fra uno sfondo chiaro e uno scuro pesa di più e sembra un errore di montaggio.

## Griglia proposta
Principi applicati: immagine quadrata 1:1; un solo valore per gap e margine interno; i due piccoli uguali, con altezza totale + gap = altezza del grande; bordi esterni allineati; stesso raggio su tutti i riquadri.

**Scelta colonne: grande 3/5, piccoli 2/5.** Ho confrontato 2/3 + 1/3 e 3/5 + 2/5 a 430 e 320 (foglio `src/variants-430.png`, `src/variants-320.png`). Con 3/5 i piccoli passano da rapporto circa 0,67 a circa 0,80, più vicini al quadrato: il bracciale si vede intero e i ciondoli hanno aria ai lati. Il grande resta chiaramente il protagonista (circa 1,5 volte la larghezza di un piccolo). Con 2/3 i piccoli restano strisce strette.

**Scelta margine: 4 px a 320/430.** Ho confrontato 0, 4, 6 e 8 px (`src/variants2-*.png`). Con 8 px, pari al padding della card, a 320 i riquadri diventano troppo piccoli. Con 0 il collage tocca il bordo. 4 px dà un bordo scuro regolare uguale al gap senza rubare spazio. Da 768 px sale a 6, da 1024 a 8.

**Raggi:** 6 px su tutti e tre i riquadri a 320/430/768; 8 px da 1024. Il riquadro immagine resta a 10 px. Con margine 4 e raggio esterno 10, il raggio concentrico sarebbe 6: coerente.

### CSS per il builder
```css
/* base: 320 e 430 */
.rc-collage{
  position:absolute; inset:0;
  display:grid;
  grid-template-columns:minmax(0,3fr) minmax(0,2fr);
  grid-template-rows:minmax(0,1fr) minmax(0,1fr);
  gap:4px;
  padding:4px;
  box-sizing:border-box;
  background:#141312;
}
.rc-collage > span{
  position:relative; display:block; overflow:hidden; min-width:0; min-height:0;
  border-radius:6px;
  background:#1b1917;
}
.rc-collage .rc-a{ grid-row:1 / 3; }
.rc-collage img{
  display:block; width:100%; height:100%;
  object-fit:cover; object-position:center;
}
@media (min-width:768px){
  .rc-collage{ gap:6px; padding:6px; }
}
@media (min-width:1024px){
  .rc-collage{ gap:8px; padding:8px; }
  .rc-collage > span{ border-radius:8px; }
}
```
Nel mockup di confronto queste regole sono sotto `html .bz-scope .dopo …` per mostrare prima e dopo nella stessa pagina.

### Risultato misurato (dopo)
| | 430 | 320 | 1440 |
|---|---|---|---|
| Immagine | 159 × 159 (card affiancate nella pagina di confronto) | 104 × 104 | 352 × 352 |
| Margine interno = gap | 4 | 4 | 8 |
| Grande | 88,2 × 151 (0,58) | 55,2 × 96 (0,58) | 196,8 × 336 |
| Piccoli | 58,8 × 73,5 (0,80) | 36,8 × 46 (0,80) | 131,2 × 164 |
| Controllo | 73,5 × 2 + 4 = 151 | 46 × 2 + 4 = 96 | 164 × 2 + 8 = 336 |

Nella pagina Rituali vera, a tutta larghezza, l'immagine è 173 px a 430 e 118 px a 320: le proporzioni restano le stesse.

## Regole
**Ritaglio (object-fit).** Tutte le foto restano `cover` con `object-position:center`. Le foto prodotto sono quadrate e riempiono il riquadro, quindi non compaiono fasce vuote. Non si usa `contain`: lascerebbe bande e rimpicciolirebbe il prodotto.

**Sfondo dei riquadri.** Un solo tono scuro neutro, `#1b1917` (il fondo della card), uguale per tutti. Si vede solo se una foto non carica o non riempie il riquadro. Non si campiona il colore dalla foto: con `cover` lo sfondo del riquadro non si vede, e un colore per foto aggiungerebbe regole senza effetto visibile. Il vecchio `#ebe6de` (avorio) va tolto: se mai comparisse, farebbe una banda chiara sul sito scuro.

**Pezzo grande.** È il **primo pezzo del set** (slot 1), come oggi. Nei set di pietre è la pietra; negli altri è il pezzo principale scelto nella lista (bruciatore, candela…). I piccoli sono slot 2 in alto e slot 3 in basso, nell'ordine del set. Eccezione da decidere solo se un set ha come primo pezzo un oggetto secondario: oggi non succede nei 24 set, tranne «Il set senso di blocco», che apre con un ciondolo.

**Foto.** Nessuna foto nuova, nessun ritocco di colore.

## Dove si vede
- Card della pagina Rituali (mockup).
- Galleria della pagina set: prima slide e miniatura. Lì proporrei lo stesso rapporto 3/5 + 2/5; gap e margine 4 px nella slide, 2 px nelle miniature (oggi 3 e 1).

## Consegna
- `collage.html`: copia della pagina Rituali con le card prima e dopo affiancate, per Il set Pietra di Luna e Il set Protezione.
- `prima-dopo-430.png`, `prima-dopo-320.png`.
- Script: `build.py`, `shot.py`, `final_shots.py`, `measure.py`.
